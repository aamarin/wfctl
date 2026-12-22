# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 33725a83b2effdc037696063f75e2ea8e89e8c1c | technical strategy |
| spec.md | f6fa6bafa71608a21805aaa025ceb68aa4318ce1 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 352c563150be7bb8da71c801b514818029fc046a | design |
| research.md | 10cf07f5bed6873c684cb63811a4595290b0f934 | planning evidence |
| data-model.md | 57f9bece529f637e4fc3979e72f6cfa7f20fdf77 | planning evidence |
| quickstart.md | 5dc391cfe4e420d6115f6337cdd585f8e704f10b | planning evidence |
| contracts/finding-table.md | 205b2a4ca85a4730b1b6f42a777d48f6b158d658 | contract |
| contracts/scope-save.md | 38ca3d66ee420a4daeb89b633e4e898c4280a1c1 | contract |
| contracts/status-checks.md | fe883db455548e58e58bf59f28e66de076e2c036 | contract |
| agreed-scope.md | 3b9c955ac20c5aff880738bbdde12263bfcf0c80 | agreed scope |
| test-plan.md (planned part) | 3c260eea34845e5cbd999508ff4c4da06941efed | test plan |
| testing-review.md | 8ae558ad17aa3b296c4e58aaf78471f18b0e8c90 | testing review |
| verification-gap.md | 61b332a420c05df46a901fba75246897eaa79f1d | planning evidence (read for the closing section) |
| probes/round006-results.md | 3da1b816f92c887c86ee3dfcce753be5f7a03c81 | probe results |
| docs/architecture/finding-records-beside-reports.md | 7a6c1b894a5b9c6a3fe1905e3a309c7e4d159d27 | design record (amended on this branch at 32d0a236, not accepted since) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| plan-review.plan.md | f260f12a24f15fce2340a218e762765748a09912 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity (f260f12a24f15fce2340a218e762765748a09912) equals round 006's `plan.md` row, so the diff against it is the plan change reviewed.
- Round scope, set by the maintainer for round 007: narrow. Reviewed only the six round 006 design corrections (PR-029 with FR-018's accepted-risk waiver, PR-037, PR-039, PR-040, PR-041, PR-042), the PR-038 addition (FR-024's testing review findings, O43, C52), and the requirements and interactions they directly affect. The rest of the plan was not re-reviewed. Earlier findings outside that scope are marked `fixed` or `open` on whether their cited evidence still holds, and no new finding was opened outside the scope.
- Changed since round 006's report, each re-read in full: spec.md, contracts/finding-table.md, contracts/status-checks.md, test-plan.md (planned part), and testing-review.md (rewritten this round, TR-022 - TR-038). design.md, research.md, data-model.md, quickstart.md, contracts/scope-save.md, agreed-scope.md, the record, and testing-policy.md match round 006.
- The maintainer's constraints on the accepted-risk waiver were read as the test for PR-029's fix: it waives without showing verification; withdrawn and accepted risk keep distinct reasons and provenance; a case covering several obligations stays outstanding while any is unresolved; missing, malformed, pending, or unauthorized decisions never silently become waivers; structural validation never implies human authorization; and the `closes` reader in `wfctl/evidence/_plan_tables.py`, which `_coverage.py` and `_walkthrough.py` `_unrun` share, is reused with no second interpretation.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity, and security and reliability.
- Conditional lenses: security and reliability applied, since the scope includes where `material_of`, an identity of a finding's text, is stored and stripped for a security finding (W17), and an authority boundary: what a `waived` entry implies about who decided.
- Deterministic checks: `uv run wfctl scope check` printed `✓ scope: issue #1298 matches the agreed scope` and `✓ acceptance-coverage: 18 of 18 agreed criteria have an obligation in the test plan`. No `[NEEDS CLARIFICATION` marker in spec.md or plan.md. `uv run wfctl status` shows `finding-records-beside-reports (amended, not accepted`. Every identity in test-plan.md's `Inputs` table matches the file on disk.
- Existing code inspected: `wfctl/evidence/_plan_tables.py` (`closes`, `_UNSETTLED`, `_ACCEPTED`, `_WITHDRAWN`), run on `accepted risk (<who>, issue #1298)`, `accepted risk (<name>, issue #1298)`, `accepted risk (maintainer, <link>)`, and `accepted risk (the agent, auto-approve)`, each `True`; `wfctl/evidence/_walkthrough.py` (`_unrun`, `_BLOCKED`, `_RAN_AT`); `wfctl/evidence/_coverage.py` (the disposition loop); `wfctl/evidence/_rounds.py` (`_record`, `_rows`, `_entries`, `_links`, `_undecided`, `undecided_majors`, `_stored_decision_problems`); `wfctl/evidence/_findings.py` (`shape_problems`, `security_findings`); `wfctl/agents/skills/test-planning/references/plan-contract.md` and `SKILL.md` on who gives `accepted risk`.
- Testing review: `testing-review.md` ran first. TR-022 - TR-028 are fixed, so PR-028 - PR-034 are fixed. TR-029 stays open as PR-035. Its nine new open findings, TR-030 - TR-038, are carried at its priority as PR-048 - PR-056.
- Tracker reads for the closing section: `gh issue list` and `gh search issues` over this repository for a probe or base-code step in test planning or plan review, read only.
- Reviewers: the lenses above, run in sequence by one agent.
- The plan copy does not match the plan the review read. The worktree guard refused `cp` of `plan.md` into the spec folder from this session, so `plan-review.plan.md` still holds round 006's plan (f260f12a24f15fce2340a218e762765748a09912) until it is copied from a session the guard allows.

## Summary

BLOCKER: 0
MAJOR: 7
MINOR: 9

No BLOCKER findings identified in this review. Seventeen earlier findings are fixed this round: PR-028 - PR-034 through the testing review, and PR-029, PR-036 - PR-043, PR-045, and PR-047 by the plan, spec, and contract changes. All six design corrections and the PR-038 addition now have a stated place in the plan.

What remains is in three groups:

1. The accepted-risk waiver. FR-018 promises that a placeholder or pending disposition is no waiver, and `closes` accepts `<who>`, `<name>`, and `<link>`, so the promise and the reused reader disagree (PR-048). The plan gives no order between the waiver, a `ran at` row, and a `Decides` line, so either an accepted risk reads `current` or a pending decision reads `waived` (PR-050, PR-057). The mixed case can drop one obligation's provenance (PR-049), and nothing says that `waived` by form isn't authorization (PR-056).
2. The sign-off waivers and the materiality-only row: their boundary cases have no case (PR-051, PR-052). A materiality-only row can't carry the security mark, so an undecided security finding stores `material_of` until a later round marks it (PR-058).
3. Smaller gaps in the cases and plan text (PR-035, PR-044, PR-046, PR-053 - PR-055, PR-059). PR-013 stays open on its evidence, as in rounds 003 and 006.

The withholding family (PR-010, PR-022, PR-027, PR-041) now counts four fixed findings. `plan.md § Reassessment § PR-010` holds its five answers and choice, and § Round 006 adds PR-041's cause. PR-058 is a fifth instance, and it's MINOR.

## Findings

### PR-001: No case shows a complete consequential row is accepted and its seven fields stored (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-001`: fixed.
  - `test-plan.md § Obligations O25; § Cases C26, C30`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: FR-006 has a case that fails if accepted fields are dropped.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-002: The pass rubric for the reruns is never fixed before they run (TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-002`: fixed.
  - `plan.md § The rerun rubric`; `test-plan.md § Obligations O26; § Cases C27`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A case can't pass on a reading chosen after its runs.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-003: The five reruns' expected results come from a source that isn't an input (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-003`: fixed.
  - `test-plan.md § Inputs` row `../1183-acceptance-driven-scope/test-plan.md`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: An edit to the recorded cases shows as an input mismatch.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-004: C13 doesn't pin every way a decided save is invoked (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-004`: fixed.
  - `test-plan.md § Cases C13`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A check added only in the wrapper fails C13.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-005: Edge cases and scenario 3 have no case (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-005`: fixed.
  - `test-plan.md § Obligations O27 - O30; § Cases C28 - C31`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: The edge cases the spec names have cases.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-006: A record the obligations rest on isn't an input (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed (withdrawn by the testing review; the maintainer turned it down in round 001)
- Evidence:
  - `testing-review.md TR-006`: withdrawn, citing `plan-contract.md`: a file the change edits gets no row.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A row for a file the change edits would mismatch once the change is written.
- Suggested response: None.
- Corroborated by: testing review

### PR-007: C19 pins only one of two stated outcomes (TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-007`: fixed.
  - `test-plan.md § Cases C19`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A test can't pin the wrong outcome for a field.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-008: Items 17 and 18 have no closing outcome, and C21 checks text order (TR-008)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-008`: fixed.
  - `test-plan.md § Obligations O23`; `§ Cases C21`.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: Each item has an outcome whether or not it holds.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-009: Completion criteria omit four walkthrough cases and the policy's commands (TR-009)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-009`: fixed.
  - `test-plan.md § Completion criteria` now names C6, C7, C12, C27, C31, and C49.
- Finding: Carried from the testing review, which marks it fixed. C49 is on the list now (TR-022).
- Why it matters: The plan can't be called done with those walkthroughs unrun.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-010: A security finding must carry `requirement` and must not

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `data-model.md § Rules 1`; `contracts/finding-table.md § Refusals` first row; `finding-records-beside-reports.md § Consequences` item 2; `spec.md §FR-007` last sentence.
- Finding: The record, spec, data model, and contract agree that a withheld security row needs `material` and `decides` and is refused for `requirement`.
- Why it matters: A consequential security finding can be recorded.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-011: New required fields in `shape_problems`/`rule_problems` would refuse every stored record written before the change

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md § Where the checks run` items 1 - 3 and 7; `_rounds.py _stored_decision_problems`
- Finding: The new checks run on the write paths only, and the materiality-only row is recognized in `_rows` without touching `shape_problems` (PR-042).
- Why it matters: Pre-change rounds and `findings.json` files keep loading.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-012: A finding with no disposition is a record state in rounds, and the plan says it isn't

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § A finding with no disposition`, which says it replaces `research.md § 2`.
- Finding: Unchanged since round 003.
- Why it matters: An implementer reading research first is pointed to the plan.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-013: The maintainer's accept of the amended record is reserved in prose, with no "Open for the maintainer" item

- Priority: MAJOR
- Category: Missing Information
- Status: open (turned down by the maintainer in round 001 and again on 2026-12-21; the check behind that decision still holds)
- Evidence:
  - `plan.md § Source Code` ("amended, waits on the maintainer's accept"); `plan.md` has no "Open for the maintainer" section.
  - `uv run wfctl status`: `architecture accepted ○ finding-records-beside-reports (amended, not accepted`.
- Finding: Outside round 007's scope, and its evidence still holds. The maintainer's check is that `wfctl status` shows the amendment unaccepted and the worktree guard refuses `gh pr create` until they accept it, and `wfctl status` still shows that.
- Why it matters: As round 001 said. The gate that decision relies on is in place.
- Suggested response: None beyond the maintainer's decision.
- Corroborated by: single reviewer

### PR-014: The amended record still says plan and testing review records ship in a later PR

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `finding-records-beside-reports.md § Consequences`, last paragraph.
- Finding: Unchanged since round 003.
- Why it matters: The record gives one answer on what exists today.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-015: The text C75 and C41 callers get is unspecified

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Summary` item 3; `§ A finding with no disposition` item 2
- Finding: Unchanged since round 003.
- Why it matters: The wording change has a stated outcome.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-016: No field holds the investigation the report promises to produce on request

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Where the investigation is kept`; `test-plan.md § Obligations O30; § Cases C31`
- Finding: Unchanged since round 003.
- Why it matters: US2 scenario 3 can be answered from the record.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-017: No case records a withheld security row that leaves off `requirement` (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-010`: fixed.
  - `test-plan.md § Obligations O16; § Cases C32`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: PR-010's contradiction can't come back in code without failing C32.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-018: No obligation or case covers the `investigation` object's rules (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-011`: fixed.
  - `test-plan.md § Obligations O31; § Cases C33`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: Code storing any value under `investigation` fails C33.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-019: C28 reads a pre-change record only through the plan review path (TR-012)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-012`: fixed.
  - `test-plan.md § Obligations O27; § Cases C28`
- Finding: Carried from the testing review, which marks it fixed. C28's next round now gives materiality-only rows (TR-027).
- Why it matters: A required field checked on the code review read path fails C28.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-020: O17 and C19's opted-in row leave `investigation` out (TR-013)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-013`: fixed.
  - `test-plan.md § Obligations O17; § Cases C19`
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A test written from O17 can't skip `investigation`.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-021: C20's `Shows` cell leaves out O26 (TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-014`: fixed.
  - `test-plan.md § Cases C20` `Shows` reads "O18, O26".
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A reader working from C20 sees that it also checks the rubric.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-022: The `investigation` object is withheld on a security finding, and neither the record nor the spec names it

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `finding-records-beside-reports.md § Consequences` and `§ Must keep catching` W15 and W16; `spec.md §FR-006`, `§FR-008`.
- Finding: Unchanged since round 003.
- Why it matters: The maintainer's accept covers the withholding rule the code applies.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, security and reliability
- Repeats: PR-010 (the withholding rule out of step across the record and the planning artifacts)

### PR-023: The data model, the contract, and two plan lines lag the plan's new sections

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` field table and § Relationships; `contracts/finding-table.md` example rows and refusals.
- Finding: Fixed in round 003's scope. PR-046 reports the same kind of lag for later additions.
- Why it matters: The test and the code read one message for each refusal.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-024: The new fields' withholding has no case for a branch-only filing setting or a failed trunk read (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-015`: fixed.
  - `test-plan.md § Cases C19`; `plan.md § Where the checks run` item 2.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: `judgment_problems` reading the branch's setting would fail C19.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-017 (a withholding rule on the new fields with no case to keep catching it)

### PR-025: No case reads an entry written after the change back through the next round, the brief, or `wfctl measure` (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-016`: fixed.
  - `test-plan.md § Obligations O32; § Cases C35`; `plan.md § Where each new field goes` Read rows.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A reader with its own list of allowed fields fails C35.
- Suggested response: Fixed.
- Corroborated by: testing review
- Repeats: PR-019 (a reader of stored entries left out of the read-back case)

### PR-026: O17's `Cases` cell leaves out C32 (TR-017)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-017`: fixed.
  - `test-plan.md § Obligations O17` `Cases` now reads "C19, C32, C34, C36, C37, C51".
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A reader working from O17 sees C32.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-027: The plan names `withhold` as where the new fields are stripped, and the write path never calls it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Where the checks run` items 5 and 6; `§ Where each new field goes` Keep and Strip rows.
- Finding: The write path and the earlier-entry path each have their named place.
- Why it matters: The implementer is pointed at the right function for `origin_commit`.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, security and reliability
- Repeats: PR-022 (the withholding rule carried to one place and not its sibling)

### PR-028: A blank line ends the `Cases` table before C38, so wfctl's readers never see C38 - C50 (TR-022)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-022`: fixed.
  - `test-plan.md § Cases` runs C1 - C53 as one table; `§ Completion criteria` names C49.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: Pre-open and the planned `checks` list see C49.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-029: C38 and C41 expect a `basis` and `reason` no source defines for spec-folder checks or an `accepted risk` walkthrough (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-023`: fixed.
  - `plan.md § Verification readiness` item 2's spec-folder paragraph (`this-change`, `commit` null, an older identity reads `needs-run`) and item 3's testing review reason; the walkthrough row's `waived` cell, which reads `withdrawn (<reason>)` and `accepted risk (<who>, <where>)` through `closes`.
  - `spec.md §FR-018` now counts `accepted risk (<who>, <where>)` as a waiver, read with the reader the coverage and walkthrough checks share, and settles the split-rule-2 question round 006 raised.
  - `contracts/status-checks.md` example reads `this-change` with no commit for the three spec-folder checks.
- Finding: The basis rule, the stale testing review's reason, and the accepted-risk reading each have a source, and they agree across the spec, plan, contract, and C38 / C41. The narrower gaps the waiver leaves are PR-048 - PR-050, PR-056, and PR-057.
- Why it matters: C38's and C41's expected values now come from the plan.
- Suggested response: Fixed.
- Corroborated by: testing review, requirements and traceability

### PR-030: C46's replay can't pass, since the C75 round also leaves PR-006 with no materiality and its doc rows fail the doc-ref rule (TR-024)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-024`: fixed.
  - `test-plan.md § Obligations O38; § Cases C46`; `plan.md § Materiality across rounds`, last paragraph; `probes/round006-results.md` C46 row.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: C46's second recording can pass against correct code.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-031: C42 - C47's rows aren't in `probes/rows_1298.json` or run against today's rules (TR-025)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-025`: fixed.
  - `probes/round006-results.md`: 16 probes at fce83378, 13 failing on the defect each names, 3 passing as guards, and the unexpected results it lists.
- Finding: Carried from the testing review, which marks it fixed. The probe results attribute each failure to its case's defect, and the two first-run failures at the wrong step changed C42 and C44's text. TR-034 (PR-052) reports the materiality-only row's boundary rows, which no probe ran.
- Why it matters: C42 - C47 and C51 can no longer fail for an unrelated reason.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-032: No case gives an open MAJOR or MINOR an `applied` row with no `material` and nothing to carry (TR-026)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-026`: fixed.
  - `test-plan.md § Cases C42`; `contracts/finding-table.md § A materiality-only row` rule 1.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: A check that looks only at findings with no row fails C42.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-033: O16 and C16 still expect a round that leaves out a MAJOR to be recorded, which FR-019 now refuses (TR-027)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-027`: fixed.
  - `test-plan.md § Obligations O16; § Cases C16, C28`; `plan.md § Risks` last-but-one row.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: C16 and C42 can both pass against correct code.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-034: Until #1343 merges, nothing recorded or failing first shows the plan-review link (TR-028)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md TR-028`: fixed.
  - `test-plan.md § Obligations O42; § Cases C50` first half.
- Finding: Carried from the testing review, which marks it fixed.
- Why it matters: AC18 rests on a test that fails first.
- Suggested response: Fixed.
- Corroborated by: testing review

### PR-035: No case carries `material` through a second round, and C45 runs only with filing off (TR-029)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-029`: open.
  - `test-plan.md § Obligations O37; § Cases C44, C45`; `spec.md §FR-021`.
  - `wfctl/evidence/_rounds.py _entries` returns the security set for `withhold_elsewhere` only when filing is off, so with filing on an earlier entry made security later keeps whatever `material_of` it stored.
- Finding: Carried from the testing review. PR-041's fix leaves the filing-on half as it was: FR-021 says nothing carries for a security finding with no filing condition, and the strip runs only with filing off.
- Why it matters: Dropping `material_of` on a carried entry, or keying the no-carry rule on `withheld`, passes every case.
- Suggested response: As TR-029 says.
- Corroborated by: testing review

### PR-036: The information contract gives an undecided MINOR no place in the report

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § The information contract` item 1 now draws from "every undecided finding in the latest round records, MINOR included, each with its recorded materiality".
- Finding: C75's PR-007 now has a place in part 1.
- Why it matters: The report carries the finding the spec says needs a decision.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-037: The information contract attributes facts to wfctl's records that the records don't hold

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § The information contract` item 1: the agent marks whether a `decides: maintainer` row is answered, from an `answered:` line or an answer under "Open for the maintainer", and labels it as its own. Both sources exist in the pipeline (`plan-contract.md` `answered:` lines; `commands/plan-review.md` "Open for the maintainer").
  - Item 2: materiality, requirement, and who decided come from the record when the row gave them, and the agent writes and labels the missing ones.
- Finding: Each fact now has a source wfctl holds or an agent label, as FR-023 asks. TR-036 (PR-054) reports that C48 doesn't check the two agent-labeled facts.
- Why it matters: #1351 won't print an answered state or a fixed finding's requirement from records that lack them.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-038: The plan leaves to this round whether "before the PR" names open testing review findings, and the records do hold them

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-024` now lists "the undecided findings of the latest testing review round, read from that round's record", says the listing adds no gate, and records that the maintainer agreed to it on 2026-12-21.
  - `plan.md § The information contract`: item 4 and the paragraphs after it name the source (`findings/testing-review/`), say no reader goes into `wfctl status --json`, pre-open, or the guard, and add C52. `test-plan.md § Obligations O43; § Cases C52`.
- Finding: The choice is recorded, the closed list in the spec is amended, and the addition has an obligation and a case. PR-059 reports that the source's reading isn't pinned to the existing reader.
- Why it matters: The contract's part 3 and C48 / C52's expected text have an answer.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-039: Two readers already count a sign-off as done, so the table's `current` column swallows the `waived` state

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Verification readiness` rule 6: "The `waived` column is read before the reader", with `plan_review`'s and `unreviewed`'s sign-off behavior named, and the mixed group's state given.
- Finding: The order is stated, and a mix of a complete run and a sign-off reads `waived`. TR-033 (PR-051) reports the older-identity and unreviewed-commit cases the rule's wording leaves open.
- Why it matters: FR-018's sign-off authority shows.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-040: `wfctl step none` can't record an exception for the testing review or a scan

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md § Verification readiness` source table: the testing review and scan rows' `waived` cells read "Never", with the reason; rule 5 says wfctl adds no waiver authority.
  - `test-plan.md § Cases C40` names `plan.plan-review` under `wfctl step none`.
- Finding: No row rests on a command form wfctl refuses.
- Why it matters: No dead branch or invented command form.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-041: `material_of` survives the stripping of an earlier entry, and § Where each new field goes doesn't list it

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md § Where each new field goes`: the Keep, Carry, and Strip rows for `material_of`, the Strip row popping every `TEXT_IDENTITIES` name, and the Classify row for every stored key (C51).
  - `plan.md § Reassessment § Round 006`: the cause (`WITHHELD`'s two jobs) and the two changes; `test-plan.md § Cases C51`; `probes/round006-results.md` C51 row (`{'material_of'}` left behind today).
  - `wfctl/evidence/_rounds.py _entries` calls `withhold` on a carried entry of a security finding, so the carry path reaches the new strip too.
- Finding: Both strip places read `TEXT_IDENTITIES`, and C51 fails by name on a key that is on neither list. TR-035 (PR-053) reports that C51 doesn't pin `withheld`, and PR-058 reports one write-path case the strip doesn't reach.
- Why it matters: W17 holds on an earlier entry made security later.
- Suggested response: Fixed.
- Corroborated by: security and reliability, architecture and boundaries
- Repeats: PR-027 (the withholding rule carried to one place and not its sibling)

### PR-042: A materiality-only row is refused by `shape_problems` and `rule_problems` before `_entries` can store it

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Materiality across rounds` rule 2 items 1 - 5: `_rows` recognizes a row whose keys are exactly `id` and `material` and passes it to neither check; any other key falls to today's refusal; an open BLOCKER and a finding not `open` are refused.
  - `contracts/finding-table.md § A materiality-only row` rules 4 and 5 and two new `§ Refusals` rows.
- Finding: The place and the refusals are named, and the read side stays as it is. TR-034 (PR-052) reports the missing boundary cases. PR-058 reports what the exact key set does to a security mark.
- Why it matters: Two implementers build the same recognizer.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification, architecture and boundaries

### PR-043: The contract's materiality-only row names the finding with `finding`, and a round's row uses `id`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/finding-table.md § A materiality-only row` example: `{"id": "PR-007", "material": "no"}`.
- Finding: The example uses the round's key.
- Why it matters: An agent copying the example isn't refused.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-044: "The finding's block of lines in the report" has no defined boundaries

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Materiality across rounds` rule 3 is unchanged: "`read_findings` gives each `Reported` the identity of its block of lines in the report".
  - `plan.md § Where each new field goes` Keep, `material_of` row: "from the finding's block in the report".
- Finding: Outside round 007's scope apart from the new `material_of` rows, which use the same undefined span. The evidence still holds.
- Why it matters: Two implementations would carry in different rounds, and C44's "unchanged block" would pin whichever span its author chose.
- Suggested response: As in round 006: define the span in rule 3, the same for both report formats.
- Corroborated by: adversarial implementation and verification

### PR-045: FR-025 has no place in the plan's file list, and the link form #1343's check needs isn't stated

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md § Source Code` lists the link and the later `tests/asking_inventory.toml` line; `§ Order of work` item 9 states the installed path plus the `../skills/...` fallback, as `speckit.clarify.md` uses on #1343's branch.
  - `test-plan.md § Cases C50` first half asserts that form.
- Finding: The link has a place, an order, and a stated form.
- Why it matters: The interim check matches what #1343's test reads.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-046: The Constitution Check's counts and the documentation tree lag round 006's additions

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § Constitution Check`: "`test-plan.md` lists 43 obligations and 52 cases". `test-plan.md § Cases` has C1 - C53, so 53 cases. C53 was added for the accepted-risk waiver.
  - `plan.md § Project Structure § Documentation`: `probes/  # rows_1298.json and the two probes that run it`. The folder holds four probe files: `test_rows_1298.py`, `test_probe_1298.py`, `test_probe_scope_1298.py`, and `test_probe_round006_1298.py`.
  - `plan.md § How the cases were checked against today's code` still says "copy the three files into `tests/`" and "All 259 probes pass at 4c1fe79f". `probes/round006-results.md` result 5 says those probes now fail on 203 of 205 cases since a0b397f9, and the round 006 probe file and its results aren't named in that section.
- Finding: The counts and the tree are closer than in round 006 but still lag, and the section that tells a reader how the cases were checked describes only the pre-a0b397f9 run.
- Why it matters: A reader rerunning the probes from that section copies the wrong files and reads 203 failures as a regression, which result 5 says they aren't.
- Suggested response: Write 53 cases, list the four probe files, and add to § How the cases were checked that `test_rows_1298.py` described the code before a0b397f9 and that `probes/round006-results.md` is the current run for C42 - C51.
- Corroborated by: single reviewer
- Repeats: PR-023 (a plan line lagging the planning artifacts)

### PR-047: The `untracked` entry's `state` and `basis` are null, outside the values the contract allows

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/status-checks.md` field table: `state` and `basis` each say "null only on the `untracked` entry".
- Finding: The example and the field table agree.
- Why it matters: An assertion written from the field table accepts the example.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-048: `closes` accepts the spec's own placeholder spelling, so a placeholder disposition reads as a waiver (TR-030)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-030`: open.
  - `test-plan.md § Obligations O34; § Cases C53` (no placeholder parameter).
  - `spec.md §FR-018`: "A disposition that is missing, malformed, pending, or still holds a placeholder isn't a waiver", and the form is spelled `accepted risk (<who>, <where>)` there, in `plan.md § Verification readiness` and in `contracts/status-checks.md`.
  - `wfctl/evidence/_plan_tables.py _UNSETTLED` names only `<person>` and `<where>`. Run today, `closes` returns `True` for `accepted risk (<who>, issue #1298)`, `accepted risk (<name>, issue #1298)`, and `accepted risk (maintainer, <link>)`.
- Finding: Carried from the testing review. This review adds that the gap isn't only `<who>`: any angle-bracket placeholder other than the two listed passes, in `_unrun`, the coverage check, and the planned list alike. FR-018 requires all three to read the disposition the same way, so a fix in `closes` itself keeps one interpretation, while a check only in `checks()` would be the second parser the maintainer ruled out.
- Why it matters: A test plan row still holding a template placeholder reads as a decided waiver in three places, which is one of the cases the maintainer named as never becoming a waiver silently.
- Suggested response: As TR-030 says. Of its two options, the one that meets FR-018's placeholder clause is changing `closes` to refuse any `<...>` placeholder, which changes all three readers together, with C53 parameters for `<who>`, `<person>`, and `<where>`. The plan should name that change in § Verification readiness, since today it says `closes` is reused as it is.
- Corroborated by: testing review, adversarial implementation and verification

### PR-049: C53's mixed case can pass with one cell's reason dropped, and no waived entry has an expected `basis` or `commit` (TR-031)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-031`: open.
  - `test-plan.md § Cases C53`; `spec.md §FR-018` ("each with its reason and who gave it"); `contracts/status-checks.md` ("A `waived` entry's `reason` starts with its authority").
- Finding: Carried from the testing review. The contract's one-authority reason form has no shape for a case closed by a withdrawal and an accepted risk at once.
- Why it matters: The provenance the maintainer asked to keep apart can be lost for the mixed case and still pass.
- Suggested response: As TR-031 says.
- Corroborated by: testing review

### PR-050: No case has an accepted-risk walkthrough that ran, so a `current` reading, which FR-018 forbids, passes (TR-032)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-032`: open.
  - `test-plan.md § Cases C53` (every parameter unrun); `plan.md § Verification readiness` walkthrough row ("an accepted risk never reads `current`"); `wfctl/evidence/_walkthrough.py _unrun` skips a case with a `ran at` row before it calls `closes`.
- Finding: Carried from the testing review. The plan's claim that `checks()` "reads the same answer" as `_unrun` holds only for unrun cases, since `_unrun` never reaches `closes` for one that ran.
- Why it matters: Code that reads the run first reports an accepted risk as `current`, which shows a waived check as verified.
- Suggested response: As TR-032 says.
- Corroborated by: testing review, adversarial implementation and verification

### PR-051: C40 has no sign-off for an older `plan.md` identity and no group mixing a sign-off with an unreviewed commit (TR-033)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-033`: open.
  - `test-plan.md § Cases C40`; `plan.md § Verification readiness` rule 6 and the plan review and review group rows.
- Finding: Carried from the testing review.
- Why it matters: A plan changed after its sign-off, or a group with an unreviewed commit, can read `waived`.
- Suggested response: As TR-033 says.
- Corroborated by: testing review

### PR-052: C43 doesn't test the materiality-only row's boundaries (TR-034)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-034`: open.
  - `test-plan.md § Cases C43`; `plan.md § Materiality across rounds` rule 2 items 1 - 5; `contracts/finding-table.md § A materiality-only row` rules 4 and 5 and `§ Refusals`; `probes/round006-results.md` (no boundary row ran).
- Finding: Carried from the testing review.
- Why it matters: A recognizer that accepts any row without a disposition passes C43, and each boundary row is refused today for another reason, so it passes before the change.
- Suggested response: As TR-034 says.
- Corroborated by: testing review

### PR-053: C51 doesn't assert that `withheld` still lists only the eight names (TR-035)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-035`: open.
  - `test-plan.md § Cases C51`; `plan.md § Reassessment § Round 006` change 2.
- Finding: Carried from the testing review.
- Why it matters: Stripping `material_of` by listing it in `withheld` passes C51 and breaks `round_problem` on the next read.
- Suggested response: As TR-035 says.
- Corroborated by: testing review

### PR-054: C48 doesn't check the two facts PR-037 made the agent's (TR-036)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-036`: open.
  - `test-plan.md § Cases C48`; `plan.md § The information contract` items 1 and 2.
- Finding: Carried from the testing review.
- Why it matters: A reference that attributes the answered state to wfctl passes C48.
- Suggested response: As TR-036 says.
- Corroborated by: testing review

### PR-055: The C42 - C51 rows reuse `needs_source`, which the rows file defines as a C37 security source (TR-037)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-037`: open.
  - `test-plan.md § Completion criteria` ("that file matches `probes/rows_1298.json`"); `probes/round006-results.md` opening paragraph.
- Finding: Carried from the testing review.
- Why it matters: Once copied to `tests/fixtures/finding-rows.json`, the materiality rows read as C37 rows.
- Suggested response: As TR-037 says.
- Corroborated by: testing review

### PR-056: O34 doesn't say what an `accepted risk` naming no authorized person reads, or which check catches it (TR-038)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md TR-038`: open.
  - `test-plan.md § Obligations O34; § Cases C53`; `spec.md §FR-018` ("wfctl checks only the disposition's form, and the reviewer still checks that the person it names made the decision").
  - `contracts/status-checks.md`: "the reason quotes the cell, so an accepted risk names who accepted it and where". `closes("accepted risk (the agent, auto-approve)")` is `True`.
  - `test-planning/SKILL.md` rule 2 and `plan-contract.md`: only a person gives `accepted risk`.
- Finding: Carried from the testing review. This review adds the contract side: its sentence says the entry "names who accepted it", and neither the contract nor `plan.md` says that `waived` is by form only. The spec says it, so this is a gap in the plan's artifacts, not in the requirement.
- Why it matters: A reader of `status --json`, such as #1351, could print an agent-written accepted risk as an authorized waiver, which is the authority boundary the maintainer asked to keep.
- Suggested response: As TR-038 says, and add to `contracts/status-checks.md` the spec's sentence that wfctl checks only the form and the reviewer checks who decided.
- Corroborated by: testing review, security and reliability

### PR-057: The plan gives no order between a closed walkthrough case and its `Decides` line, so a pending decision can read `waived`

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md § Verification readiness` rule 1: "A walkthrough case with a `Decides` line reads `needs-run`, and its reason names who decides." The walkthrough row's `waived` cell: every obligation the case shows `closes`, and "`_unrun` already skips a case on that test, so `checks()` reads the same answer".
  - `spec.md §FR-018`: "A walkthrough case with a `Decides` line waits on that person, so it reads `needs-run`", and "A disposition that is ... pending ... isn't a waiver".
  - `wfctl/evidence/_walkthrough.py _unrun`: the all-closed check `continue`s before `_BLOCKED` (`Decides: <who>` or `escalated as E<n>`) is read, so `_unrun` drops a case whose obligations all close even while its evidence row says `Decides:`.
  - `test-plan.md § Cases C40` has a `Decides: maintainer` case only with open obligations; C53 asserts that `checks()` and `_unrun` agree on every parameter and has no `Decides` parameter.
- Finding: The plan states two rules that disagree for one input, a case whose obligations all close and whose evidence row still carries `Decides:` or `escalated as E<n>`. Rule 1 reads it `needs-run`. The waiver cell, by reusing `_unrun`'s answer, reads it `waived`. That input is ordinary: an escalation gets a `Decides` line, the person then accepts the risk, and the obligation's cell changes while the evidence row may keep its line. It also arises when the agent writes `accepted risk` itself while the decision is still pending, which `closes` can't tell apart (PR-056). Not from round 006's fixes. The waiver row is new in round 007.
- Why it matters: One reading shows a decision as still waiting after the person made it. The other shows a pending decision as a settled waiver, which is what the maintainer said must never happen silently. C53's agreement assertion pins `_unrun`'s order without anyone choosing it.
- Suggested response: State the order in § Verification readiness. A `Decides` or escalation line outranks the waiver, so the case reads `needs-run` naming who decides, which keeps a pending decision visible. If that line is stale once the person accepts, the fix is removing the line, which is a test plan edit. Add a C40 or C53 parameter with all obligations closed and a `Decides:` line, and say whether `_unrun` keeps its current order. If it does, the C53 agreement assertion has to exclude that parameter.
- Corroborated by: adversarial implementation and verification, security and reliability

### PR-058: A materiality-only row can't carry the security mark, so an undecided security finding stores `material_of`

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `plan.md § Materiality across rounds` rule 2 item 1: a materiality-only row's keys are exactly `id` and `material`; item 3: any other key with no disposition is refused by `shape_problems`. `contracts/finding-table.md § A materiality-only row` rule 4.
  - Rule 4 and `§ Where each new field goes` Keep, `material_of` row: `material_of` is stored "except on a security finding". `finding-records-beside-reports.md § Must keep catching` W17.
  - `wfctl/evidence/_findings.py security_findings` takes a finding as security from its row's `security` or `vulnerability`, a `same_as` link, or a stored mark. `shape_problems` needs a `disposition` on any row today, so an undecided finding can't be marked.
  - `spec.md §FR-019`, `§FR-020`, and `§ Edge Cases` ("The agent states it on each round" for a withheld security finding).
- Finding: A finding that is a security finding by its own nature, open, with no disposition yet, and with no earlier round marking it, has no way to say so in a materiality-only row. wfctl reads it as an ordinary finding and stores `material_of` beside `material`, which W17 forbids. The agent's only way to give the mark is a disposition, so FR-020's materiality-only row isn't available for a new security finding. A later round's mark strips the identity through `withhold`, so the exposure lasts between rounds. Under the security lens it isn't material: the identity is a hash of report text the spec folder already holds, and `wfctl measure` doesn't copy it.
- Why it matters: It contradicts the record's must-keep list in one write-path case the plan doesn't mention, and C45 and C51 don't reach it.
- Suggested response: Allow `security` and `vulnerability` beside `id` and `material` in the materiality-only key set and say so in the contract's rule 4, with a C45 parameter. Or state in rule 4 that a new security finding takes a disposition, such as `unverified` with evidence kind `held`, before it can be marked.
- Corroborated by: security and reliability, architecture and boundaries
- Repeats: PR-041 (the withholding rule carried to one place and not its sibling)

### PR-059: The "before the PR" testing review source isn't pinned to the reader that already defines undecided

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § The information contract`, the paragraph after item 4: "The source is the latest round record in `findings/testing-review/`, and its entries with no disposition are the findings."
  - `wfctl/evidence/_rounds.py _undecided` reads an entry as undecided only when its `status` is `open` and it has no disposition. `undecided_majors` also checks that the latest round's `reports` digest matches the current report, and otherwise treats every open finding as undecided.
  - `spec.md §FR-024`: "the undecided findings of the latest testing review round, read from that round's record".
- Finding: The plan's wording differs from wfctl's own definition in two ways. An entry with no disposition whose status is `fixed` would be listed. A latest round recorded against an older `testing-review.md`, after the testing reviewer has rewritten it, would list the old round's findings and leave out the new ones. Not from round 006's fixes. The addition is new in round 007.
- Why it matters: #1351 and the agent could print different lists from the same record, and the stale-round case drops the very findings C76 showed an agent dropping.
- Suggested response: Say the list is what `_undecided` returns for the latest round, and that a round whose report digest doesn't match the current `testing-review.md` lists every open finding of the report, as `undecided_majors` does. Have C52 name `_undecided`.
- Corroborated by: architecture and boundaries, requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 - FR-017 | as in round 006 | not re-reviewed this round |
| FR-018 | § Verification readiness, the source table and rules 1 - 6 | PR-029, PR-039, PR-040, PR-047 fixed; PR-048 - PR-051, PR-056, PR-057 |
| FR-019, FR-020 | § Materiality across rounds rules 1, 2 | PR-030 - PR-033, PR-042, PR-043 fixed; PR-052, PR-058 |
| FR-021 | § Materiality across rounds rules 3, 4; § Where each new field goes `material_of` rows | PR-041 fixed; PR-035, PR-044, PR-053, PR-058 |
| FR-022 | § Materiality across rounds rule 5 | covered by C47 |
| FR-023 | § The information contract items 1 and 2 | PR-036, PR-037 fixed; PR-054 |
| FR-024 | § The information contract item 4 and the paragraphs after it | PR-038 fixed; PR-059 |
| FR-025 | § Source Code, § Order of work item 9 | PR-034, PR-045 fixed |
| SC-003 | the unit cases | PR-048, PR-050, PR-052, PR-057 each name a check with no failing case |
| SC-004 | O41, C49 | PR-028 fixed |
| US3 scenario 8 | § Verification readiness plan review row | covered by C40 |

## Assumptions challenged

- "`_unrun` already skips a case on that test, so `checks()` reads the same answer rather than a second reading of the cell" (`plan.md § Verification readiness`, walkthrough row). It holds for the `closes` reading itself. It doesn't hold for the order around it: `_unrun` reads `ran at` before `closes` (PR-050) and `closes` before `Decides` (PR-057), and the plan states a different outcome for both.
- "wfctl checks only the disposition's form" (`spec.md §FR-018`). It holds, and it is why PR-048 and PR-056 matter: the form check is the only check wfctl makes before printing `waived`, and today it passes placeholders and a non-person.
- "No new reader goes into `wfctl status --json`, pre-open, or the worktree guard" (`plan.md § The information contract`). It holds for the PR-038 addition. The list is read by the agent now and by #1351 later, so the reading rule PR-059 asks for lives in the reference and #1351, not in a gate.

## Reviewer disagreement

- None identified. The testing review's `Disagreements` section is empty. This review agrees with each carried TR finding, and adds the evidence noted in PR-048 and PR-056.

## Strengths worth preserving

- FR-018 now names the reader (`closes`) and says it is shared by three places, so the accepted-risk waiver can't grow a second parser without a visible change to that one function.
- Rule 6 states the read order for the sign-off waivers and names the two readers that would otherwise hide them.
- The PR-038 addition changes what the report lists and nothing else, and says so in three items.
- § Round 006 explains PR-041 by mechanism (`WITHHELD`'s two jobs) and adds a case that fails on any unclassified key, which closes the class for stored keys rather than the one field.

## Why rounds 004 - 006 kept finding scenarios nobody had exercised

Each round found a scenario no case or probe had run, and this round found three more (PR-048, PR-050, PR-057). The pattern has moved with each fix, and the record of rounds 004 - 006 (`plan.md § Reassessment`, `verification-gap.md`, `probes/round006-results.md`) shows its mechanism.

1. Round 004 found facts that existing code computes, such as the security set and the rules every row already passes, checked only by reading. The fix was to run every case's rows against today's code.
2. Round 005 found that the probes ran rows the probe author wrote, not the rows the case text gave. The fix was to make rows data that both the probe and the test load.
3. Round 006 found a field (`material_of`) added to the spec and record after the probes ran, and six new cases (C42 - C47) that were never probed. The fix was to run those rows, which `probes/round006-results.md` did.
4. Round 007's gaps came after that probe run as well. `closes` accepting `<who>` was found by running `closes` (TR-030). The `ran at` and `Decides` order was found by reading `_unrun` against the new rule (TR-032, PR-057). The materiality-only row's boundaries were never written as rows, so no probe could run them (TR-034).

The common cause is that the probe step checks the rows a planner wrote. It doesn't check the inputs a new rule partitions, or how that rule composes with conditions an existing reader already evaluates in a fixed order. Each round's fixes add rules and cases after the last probe run, and nothing ties the probe results to the planned part's identity. So the next reviewer, reading from a new angle, finds the next untried input. Each fix answered its finding, which `verification-gap.md` already names as cause 1.

This is a reusable gap in test planning and review preparation, not something particular to #1298. A plan that reuses an existing reader for a new rule has three duties that no step asks for today:

1. List each input class the rule distinguishes, its negative and boundary classes included, as rows.
2. State the rule's order against the conditions the reused reader already evaluates.
3. Run the rows again whenever the planned part changes.

`verification-gap.md` covers the first half of this as a candidate change, and leaves its owner and placement as open questions for the maintainer.

No issue owns it that this review could find. Searches of the tracker for a probe or base-code step in test planning or plan review found the methodology epics #623 (testing methodology), #1039 (plan-review methodology), and #1079 (verification-guided design), and narrower issues that don't cover it: #961 checks failing commits after implementation, and #1046 and #1300 cover how a row records a failure. A follow-up would fit as one issue under #623, filed from `verification-gap.md` with the two additions above. This branch doesn't need to implement it.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.

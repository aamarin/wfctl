# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | d68f933c13ede9c88472fd88c5c6cf5f2f3e1712 | technical strategy |
| spec.md | 471339f76144c6be49a20be8976ad2f5ab03100a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 71c48b4959d3a8259253892f439a430734deca63 | design-record index |
| research.md | 230b3a71f8da2009957a2124e8bebcc385eacd7f | planning evidence |
| data-model.md | c9a066aa073a0257bb643e0eeb78f515c38865ec | planning evidence |
| quickstart.md | 256341f5ed57768e24e2e05743a3a52e7fe24d7d | planning evidence |
| contracts/cli.md | 0274c967cf7a54b302f58a2dc8db34f3486df487 | contract |
| test-plan.md | 88d085da5f70779a726f3b364216daaa7a50edcf | test plan |
| docs/architecture/records-hold-testing-policy.md | 6ba1d02ce4b0464ca34d6211769f565cc96872f7 | accepted record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted record |
| wfctl/agents/skills/testing-strategy/SKILL.md | d1e742c9bb6f44264af60b7fac3bfef0e77c8b7e | shape source (sections 6, 10, 12) |
| wfctl/agents/skills/testing-strategy/policy-record-template.md | 936736faa881154e9cf4d77807a6a3348c1b1266 | shape source (skeletons) |
| plan-review.plan.md | d68f933c13ede9c88472fd88c5c6cf5f2f3e1712 | base of this re-review |

## Review scope

- Re-review: the earlier report and the plan copy exist, and the copy's
  identity equals the earlier report's `plan.md` row.
- Changed since the earlier report: nothing in `plan.md`. The diff of the copy
  against `plan.md` is empty.
- Inputs whose identity no longer matches the earlier report, each re-read in
  full and the whole plan reviewed against it: `spec.md` (FR-007's accepted
  fix), `data-model.md` (the accepted `fix` string), `quickstart.md` (step 1's
  drawing), and `test-plan.md` (C10 and C18 wording, its `Inputs` identities).
  Every other row matches. `test-plan.md`'s `Inputs` rows match each file's
  current identity, so no `/test-planning` run was owed before this review.
- Design records: `design.md` lists no level-3 design record. Its Level 2
  section names `records-hold-testing-policy` and
  `a-rule-is-expressed-as-a-check`, read as accepted design context. Both, and
  the skill, are unchanged since the earlier report, so its quotations of them
  stand.
- Constitution: `.specify/memory/constitution.md` is absent; the review went on
  without one.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the rubric's verification
  lens over `test-plan.md`).
- Conditional lenses: security and reliability did not apply. The change reads
  record files and writes nothing, and `wfctl arch agent-accept` refuses every
  `testing-policy*` record by name before any shape check (`contracts/cli.md
  §Unchanged`).
- Existing code inspected, at `HEAD` (the implementation is now committed):
  `wfctl/arch/_records.py` (`POLICY_PREFIX`, `POLICY_KEYS`,
  `policy_shape_problems` and its two `fix` strings, `validate`'s VR-007,
  kind, threat-code, failure-row, and accepted-drawing checks),
  `tests/test_testing_strategy_skill.py` (`_shape_problems`,
  `_assert_policy_keys`, `_assert_scope_sections`,
  `test_section_10_names_the_keys_and_sections_wfctl_checks`), and section 10
  of the skill. Code was read to check the artifacts' claims, not reviewed.
- The quickstart was not run; a scratch run was refused by the host's
  permission layer, so PR-009 was judged against `validate`'s code.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. PR-007, PR-008, and PR-009 are
fixed, with PR-001 through PR-006 still fixed. The accepted fix in `spec.md`
and `data-model.md` is now superseding alone, which agrees with the accepted
record, `design.md`, and the skill. The one open finding is new and small: C18
in `test-plan.md` describes its non-vacuity check as one empty record reporting
all four sections, which no single record can do.

## Findings

### PR-001: The drift guard design.md promises between section 10 and the code is not planned

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §FR-013`; `test-plan.md §Obligations` O19, `§Cases` C10 and C18.
  - `plan.md §Source Code`: `tests/test_testing_strategy_skill.py` carries C10
    and C18.
- Finding: The suite reads the shape through wfctl's check, and C18 holds the
  skill's prose to the code's constants.
- Why it matters: Fixed in an earlier revision.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation
  and verification

### PR-002: The plan's file list omits an export cli.py needs, and its import note contradicts it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Source Code` and `§Constitution Check` import item, unchanged.
- Finding: The export line, the import note, and every case's file agree.
- Why it matters: Fixed in an earlier revision.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-003: Three requirement clauses and one success criterion have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O17/C19 (FR-011), O11/C20 (FR-005), O18/C21 (SC-001), O13
    (redraw path).
- Finding: Each gap has a case or a stated reason it needs none.
- Why it matters: Fixed in an earlier revision.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-004: The design gate holding brainstorm is new behavior the spec doesn't state

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-012`; `test-plan.md` O15/C17.
- Finding: The spec states the gate behavior, and C17 covers the list the gate
  reads.
- Why it matters: Fixed in an earlier revision.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-005: The accepted-record fix ignores the amend-and-re-accept path FR-008 covers

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-007`: names the fix for each status, and says why an accepted
    record has only one.
- Finding: The spec says which fix the refusal names on a re-accept or redraw:
  FR-008's refusal carries the accepted record's fix, which is superseding
  (`data-model.md §Shape problem`: "is the same for every problem on one
  record").
- Why it matters: Fixed; the answer no longer conflicts with an accepted
  record (PR-007).
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-006: The quickstart's expected accept output leaves out blockers its record will get

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `quickstart.md` step 1 and `contracts/cli.md §wfctl arch accept`, as
    before.
- Finding: The accept output matches what `accept_blockers` prints for that
  record.
- Why it matters: Fixed in an earlier revision.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-007: The accepted-record fix tells the person to edit an accepted policy, which an accepted record says is never done

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-007`: "The fix for an accepted record is a record that
    supersedes it, since an accepted record isn't edited or renamed
    (`records-hold-testing-policy`, and sections 6 and 12 of the skill)."
  - `data-model.md §Shape problem`: the accepted `fix` is "supersede it with a
    record that has a testing policy's shape, or with one whose name doesn't
    start with testing-policy".
  - `docs/architecture/records-hold-testing-policy.md §Consequences`,
    `design.md §Level 1`, and the skill's sections 6 and 12, each unchanged
    since the earlier report, all say an accepted policy is superseded and not
    edited.
  - `spec.md §User Story 2` ("stays in force until a second record supersedes
    it") and `contracts/cli.md §wfctl doctor` ("with the accepted fix") agree.
  - `wfctl/arch/_records.py` `policy_shape_problems`: the accepted branch
    returns the same supersede string the data model gives.
- Finding: The amend path is gone from both the spec and the data model. The
  spec, the data model, the contract, `design.md`, the accepted record, and
  the skill now give one answer for an accepted malformed policy.
- Why it matters: Fixed by the revised spec and data model.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-008: C10 can pass vacuously on the template skeletons once the helpers call wfctl's check

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C10: "The helper fixes the slug to `testing-policy`
    and the status to `proposed`, so the check always runs, and
    `_assert_policy_keys` still asserts the text has frontmatter."
  - `test-plan.md §Cases` C18: keys read "from the clause between 'frontmatter
    holds only' and 'and either'", plus a non-vacuity check on the helper.
  - Skill section 10: "when its frontmatter holds only `status`, `diagram`,
    `governs`, and `supersedes`, and either:", so the clause holds exactly
    the four keys.
  - `tests/test_testing_strategy_skill.py` `_shape_problems`: builds the
    `Record` with `slug=POLICY_PREFIX` and `status="proposed"`, as C10 says.
- Finding: Both gaps are closed. The slug and status no longer come from the
  caller's name, so the check runs on every skeleton, and C18 names the text
  it reads the keys from. The wording of C18's non-vacuity clause is a
  separate, smaller gap, PR-010.
- Why it matters: Fixed by the revised test plan.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-009: Quickstart step 2's "two ⚠ lines" depends on a drawing it doesn't describe

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `quickstart.md` step 1: "a fenced drawing under `## Boundary` whose labels
    also appear in the record's text, and a `## Log` section, so the only
    problems are the two shape problems."
  - `wfctl/arch/_records.py` `validate` VR-007: warns on a label with no word
    in the record outside `## Boundary`. The kind, threat-code, failure-row,
    and SVG-edge warnings don't fire for a `data-flow` fence with no threat
    model, and the accepted-drawing checks don't run on a proposed record.
- Finding: Step 1 now states the condition that keeps VR-007 quiet, so step 2's
  two ⚠ lines follow. Not confirmed by a run; see `## Review scope`.
- Why it matters: Fixed by the revised quickstart.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-010: C18 describes its non-vacuity check as one empty record reporting all four sections, which no record can do

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C18: "and the helper C10 uses reports all four
    sections on an empty record, so C10 can't pass by checking nothing".
  - `spec.md §FR-003` and `§FR-004`, `data-model.md §Shape problem`: a record
    with no `governs` line is repo-wide and gets only the `## Rules` and
    `## Exemptions` problems; `## Adds` and `## Relaxes` are checked only on a
    record with a `governs` line.
  - `tests/test_testing_strategy_skill.py`
    `test_section_10_names_the_keys_and_sections_wfctl_checks`: uses two
    records, an empty repo-wide one and an area one carrying `## Rules`, and
    checks the union of their sections.
- Finding: As written, C18's last clause can't be met: an empty record reports
  two sections, not four. The committed test resolves it with two records, so
  the case works, but the test plan doesn't say so, and a reader holding the
  test to its case would see a mismatch.
- Why it matters: Bounded. It forces no behavioral guess and the guard it asks
  for exists. It is a case description that doesn't match its own spec.
- Suggested response: Reword C18's clause to say the helper reports `## Rules`
  and `## Exemptions` on an empty repo-wide record and `## Adds` and
  `## Relaxes` on an area record, so the four together match section 10.
- Corroborated by: adversarial implementation and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | data-model.md §Policy record; plan.md §Summary | covered (O4, O5) |
| FR-002 | data-model.md §Shape problem (Key) | covered (C1) |
| FR-003 | data-model.md §Shape problem (Repo-wide section) | covered (C2) |
| FR-004 | data-model.md §Policy record, §Shape problem (Area rows) | covered (C3, C11) |
| FR-005 | research.md §R-002 | covered (C12, C20) |
| FR-006 | plan.md §Summary; data-model.md §Finding | covered (C6, C7) |
| FR-007 | data-model.md §Shape problem fix lines; contracts/cli.md | covered (O16); PR-007 fixed |
| FR-008 | plan.md §Summary; contracts/cli.md | covered (C8, C15; redraw by O13's reason) |
| FR-009 | research.md §R-001; contracts/cli.md | covered (C9) |
| FR-010 | plan.md §Technical Context; research.md §R-004 | covered (C10) |
| FR-011 | contracts/cli.md §Unchanged | covered (C19) |
| FR-012 | plan.md §Summary; research.md §R-001 | covered (C17) |
| FR-013 | plan.md §Source Code (test_testing_strategy_skill.py) | covered (C10, C18); PR-010 |
| SC-001 | test-plan.md O18 | covered (C21) |
| SC-002 | test-plan.md C8 | covered |
| SC-003 | spec.md §Validation Strategy; test-plan.md C10 | covered |

## Assumptions challenged

- A record changed to `accepted` by hand, as quickstart step 4 does, gets no
  doctor line beyond the shape problems once it is fixed (step 5). Implicit in
  `quickstart.md`. `validate`'s accepted-record checks warn only on a drawing
  problem or a drawing changed since a signed-off fingerprint, and a Log with no
  fingerprint gets no warning, so the claim holds by the code; not confirmed by
  a run.
- A repository whose arch root predates wfctl has no accepted record named
  `testing-policy*` in another format. Carried from the earlier reports: noted,
  not filed, since `records-hold-testing-policy` reserves the prefix.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- One function feeding both `validate` and `accept_blockers`, so doctor,
  accept, check-accept, the listing, and the design gate cannot disagree.
- The fix for an accepted policy now has one wording across the spec, the data
  model, the contract, and the skill, which is the agreement `design.md §Not
  doing` item 1 asks for.
- C10 pins the slug and status the check runs under, so the suite's verdict on
  a skeleton can't be silenced by the name it's given.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

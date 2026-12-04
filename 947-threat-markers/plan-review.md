# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 0a6f23f364474b08060ebc7e570253eb46c9a6a8 | technical strategy |
| spec.md | ca3b9d0086e2ec2327b78820971139ff611d033a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 17c479aea625f7e02112b115205cca89bf9d75cc | design-record index |
| research.md | 884d542237684cc7f1dcfed0cb3b2542de1a5ab1 | planning evidence |
| data-model.md | 8b06f0b4d2b4aaf315d926be3c753c250117118c | planning evidence |
| quickstart.md | 597607ed09bb0e604a29c874d693345543e6d05b | planning evidence |
| contracts/doctor-and-accept.md | 59f5fc3695b7308a697fc80d3eb87a619ba92357 | planning evidence |
| test-plan.md | 10cbcd207442ef83ea79aea4324843615eaf1bae | test plan |
| plan-review.plan.md | 1bf631107b60d2b29c5ac31681778793e25adebd | base of this re-review |

## Review scope

- Re-review: the earlier report and the plan copy both exist, and the copy's
  identity matches the earlier report's `plan.md` row
- Changed since the earlier report: `plan.md §Technical Context`, the Scale
  line only. It now says the seven threat model records are accepted or
  superseded, so `doctor` doesn't read them, and that none has a marker on
  its drawing. Reviewed with `§Summary`, the Constitution Check, and the
  test plan's C12, which the line's claim rests on
- Changed inputs, each re-read in full and the whole of `plan.md` reviewed
  against it: `spec.md` (FR-023's condition, a bullet-list edge case, the
  Key Entities item), `research.md` (R-003's item rule), `data-model.md`
  (§Item code, §Uncoded item, §Placement note), `test-plan.md` (C12, C27,
  C28, Inputs). `design.md`, `quickstart.md`, and
  `contracts/doctor-and-accept.md` match their earlier rows
- The `test-plan.md` row is the content this review read. The review then
  replaces that file's `## Assessment` section, so its identity on disk
  differs from the row afterwards
- Design records: `design.md § Software design decisions` lists none. The
  branch has no commits past `main` and a clean tree, so the accepted level-2
  set is the one the earlier review read; the ones the plan leans on are
  `contexts-are-packages`, `layer-model`, `testing-policy`,
  `a-rule-is-expressed-as-a-check`, `agent-accepts-own-records`,
  `prompt-approves-person-commands`, `record-drawing-can-be-svg`, and
  `security-change-needs-threat-model`
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability applied. The feature adds
  refusals to `wfctl arch accept`, a person-gated command, puts a note in
  front of the person who accepts, and parses author-written record text and
  SVG labels inside `wfctl doctor`, which must not stop on bad input (FR-016)
- Existing code inspected: `wfctl/cli.py` `_accept_record` lines 3317-3377
  (where `accept_blockers`, `kind_refusals`, and the predecessor refusal each
  exit 1 before the dry-run result). The seven records under
  `docs/architecture/` with a `## Threat model` section, read with the data
  model's item rule: each has items in all three lists, all numbered, none
  coded, and every one is accepted or superseded. No `<text>` element under
  `docs/architecture/` holds only a code
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. The three earlier-open findings
are fixed: FR-023 now ties the note to no blocker of any kind and C28 tests a
blocked record (PR-011), bulleted items count as items in the spec, research,
data model, and C27 (PR-012), and C12 runs each record's real status and
asserts the reader finds items, with the Scale line corrected (PR-013). One new
MINOR finding is what's left of PR-011: the data model names only
`accept_blockers` as the note's condition, while accept also refuses through
`kind_refusals` and the predecessor check.

## Findings

### PR-001: The accept-side check has no status condition, and accepted records do reach accept_blockers

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-017`, US2 scenario 7, Clarifications Q5
  - `data-model.md §When the check skips the marker comparison`, last
    paragraph
  - `test-plan.md` O25 and C25
- Finding: Fixed in an earlier review and unchanged since.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation
  and verification

### PR-002: C12 checks only the records that are already quiet by status

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C12
- Finding: Fixed in an earlier review. C12 was rewritten again for PR-013,
  and the rewrite keeps every record in scope.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-003: C14 asserts three of the five rules O14 claims

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C14: asserts FR-001 to FR-005 by name
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-004: The contract's doctor lines don't match doctor's output, or the data model's order

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/doctor-and-accept.md § wfctl doctor` and `data-model.md
    §Problems`: same order
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-005: The heading rules for the section and its three lists are unstated

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases`, `research.md §R-003`, `data-model.md §Item code`,
    `test-plan.md` C8
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-006: A record with one broken SVG among several gets item warnings for the broken one's markers

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases`, `research.md §R-002`, `data-model.md §When the
    check skips the marker comparison`, `test-plan.md` C11
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-007: An uncoded item in a coded list gets no notice

- Priority: MINOR
- Category: Enhancement Suggestion
- Status: fixed
- Evidence:
  - `spec.md §FR-021`, `data-model.md §Uncoded item`, `test-plan.md` O26 and
    C26
- Finding: Unchanged since the earlier review. `§Uncoded item` now also
  numbers a bulleted item by its position, so FR-021's message has a number
  for it.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-008: The contract's example marker sits on the skeleton's edge label

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/doctor-and-accept.md § The marker`
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-009: Whether a heading matches whole or by prefix is unstated, and R-003 overstates its agreement with has_threat_model

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases`, `research.md §R-003`, `data-model.md §Item code`,
    `test-plan.md` C8
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-010: A record whose only SVG is broken loses the list-only checks the edge case keeps running

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-012`, `data-model.md §When the check returns nothing`,
    `test-plan.md` C11
- Finding: Unchanged since the earlier review.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-011: FR-023 prints the placement note whenever the marker check passes, and the data model prints it only when every blocker passes

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-023`: the note prints when the command reads a record with
    markers "and finds no blocker of any kind"
  - `data-model.md §Placement note`: the CLI prints it "only when
    `accept_blockers` returns nothing at all, so a refused accept shows its
    blockers and no note"
  - `test-plan.md` C28: "a record with markers and any blocker, such as a
    failing step, prints its blockers and no note"
- Finding: The spec and the data model now both withhold the note from a
  blocked record, and C28 pins it with a failing step. The narrower gap left
  over, that the data model names only `accept_blockers` while accept refuses
  through two other routes too, is filed as PR-014.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-012: A threat model written as bullet items never triggers FR-022, so a record with no codes and no markers still passes accept

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases`: a bulleted list's items count the same way, "so
    a bulleted threat model can't skip FR-022"; Key Entities: an item is
    "numbered or bulleted"
  - `research.md §R-003` and `data-model.md §Item code`: an item matches
    `^(?:\d+[.)]|[-*+])\s`, and its code is read with the same prefix
  - `data-model.md §Uncoded item`: a bulleted item's number is its position
  - `test-plan.md` C27: a proposed record with `-` bullets and no codes gets
    the same "items have no codes" warning and blocker as the numbered one
  - `research.md §R-003`: the setext, HTML, and other-level heading forms are
    stated as accepted, with the reason that the security reviewers' grep
    misses them too
- Finding: The bullet route is closed and tested. The heading-form route the
  earlier review also named is now an accepted gap stated in research with its
  reason, beside the spec's edge case, which is the second of the two
  responses the earlier review offered.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: security and reliability, adversarial implementation and
  verification

### PR-013: C12 is vacuous with each record's real status, and fails under FR-022 if the status filter is bypassed by passing proposed

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C12: runs `validate` and `accept_blockers` over every
    record "each with its real status", asserts no marker problem, then
    asserts the reader finds at least one item in each of the seven threat
    models
  - `plan.md §Technical Context`, Scale: all seven are accepted or
    superseded, so `doctor` doesn't read them, and none has a marker on its
    drawing, so none is refused on its next redraw
  - `docs/architecture/`: read with the data model's item rule, each of the
    seven has items in all three lists (between 2 and 32 per list), none
    coded; no `<text>` holds only a code
- Finding: With the real status, the `accept_blockers` half of C12 fails if
  an accepted drawing ever carries a code-shaped label, and the item-count
  half fails if the reader misreads the existing numbering, so the case can
  fail for the right reasons and can't fail on a correct tree. The Scale line
  now gives the status and the absence of markers as the reasons.
- Why it matters: Fixed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-014: The data model ties the placement note to accept_blockers alone, and accept also refuses through kind_refusals and the predecessor check

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-023`: no note when the command finds "a blocker of any kind"
  - `data-model.md §Placement note`: "The CLI prints it only when
    `accept_blockers` returns nothing at all"
  - `contracts/doctor-and-accept.md`: "When the blockers pass ... the command
    prints the placement note ... before its usual result"
  - `wfctl/cli.py` `_accept_record` lines 3317-3361: `accept_blockers`,
    `_arch.kind_refusals(record)`, and a `predecessor_outcome` of kind
    `refuse` each lead to `raise typer.Exit(1)`, and only the first is
    `accept_blockers`' own output
  - `test-plan.md` C28: the blocked case uses a failing step, which is an
    `accept_blockers` result
- Finding: An implementer reading the data model can print the note right
  after `accept_blockers` comes back empty, and a record with matching
  markers and a declared-kind refusal or a predecessor refusal then prints
  the note and is refused. The spec says no note there, and the contract's
  "before its usual result" points to printing after line 3361. C28 doesn't
  tell the two placements apart.
- Why it matters: The note says to look at the drawing "before accepting", so
  printing it above a refusal tells the person to check a record they can't
  accept yet. Bounded: the exit code and the refusal are right either way.
- Suggested response: Say in `data-model.md §Placement note` that the note
  prints after every refusal accept makes has passed, not only
  `accept_blockers`, and add a C28 case with matching markers and a
  `kind_refusals` refusal that asserts no note.
- Corroborated by: requirements and traceability, adversarial implementation
  and verification

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 to FR-005 | plan.md §Summary, contracts § The item form | covered; C14 |
| FR-006 to FR-008 | plan.md §Summary, contracts § The marker | covered |
| FR-009 | research.md §R-004 | covered |
| FR-010, FR-011 | data-model.md §Problems, research.md §R-001 | covered |
| FR-012 | data-model.md §When the check returns nothing | covered |
| FR-013 | research.md §R-003 | covered |
| FR-014 | plan.md §Technical Context | covered |
| FR-015 | research.md §R-005 | covered |
| FR-016 | research.md §R-002, data-model.md §When the check skips | covered |
| FR-017 | plan.md §Summary and §Structure Decision, data-model.md, contracts § accept | covered |
| FR-018, FR-020, FR-021 | data-model.md §Problems, §Uncoded item | covered |
| FR-019 | research.md §R-004 | covered |
| FR-022 | plan.md §Summary, research.md §R-003 and §R-007, data-model.md §Item code and §Problems row 1 | covered; C27 includes bullets |
| FR-023 | plan.md §Summary and §Source Code, research.md §R-008, data-model.md §Placement note, contracts | covered; PR-014 |
| FR-024 | plan.md §Summary, research.md §R-008 | covered; C29 |
| SC-001 | quickstart.md step 5, test-plan C16 | covered |
| SC-002 | test-plan C1 to C4, C19, C20 | covered |
| SC-003 | plan.md §Technical Context, test-plan C12 | covered |
| SC-004 | test-plan C15 | covered |

## Assumptions challenged

- "seven records in this repo carry a threat model today. All are accepted or
  superseded ... and none has a marker on its drawing" (`plan.md §Technical
  Context`). Verified for today's tree: statuses read from each record, and no
  `<text>` under `docs/architecture/` holds only a code.
- Counting `-`, `*`, and `+` lines as items (`data-model.md §Item code`).
  Holds for the seven records, which use only numbered items. A thematic break
  written `* * *` or `- - -` inside one of the three lists would match
  `^[-*+]\s` and read as an uncoded item. Not filed: no record uses one, and
  the result is a refusal the author can see, not a silent pass.
- The placement note prints once accept's refusals have passed
  (`contracts/doctor-and-accept.md`). Holds if the print sits after
  `_accept_record` line 3361; PR-014 is the reading that puts it earlier.
- A record with a threat model can't be agent-accepted, so the user's accept
  is where the note is seen (`research.md §R-008`). Unchanged since the
  earlier review, which verified `_refuse_threat_model` runs before the
  blockers.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- C12 now pins the one way FR-022 could reach an accepted record, a
  code-shaped label on its drawing, against the real tree, so the claim in the
  Scale line is tested rather than asserted.
- Bullets were folded into the item rule itself, so FR-021, FR-022, and the
  item-number message all see them without a second code path.
- The placement note is still computed in `_records` and printed by the one
  accept function `check-accept` and `--dry-run` share.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

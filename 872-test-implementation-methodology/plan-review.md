# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b1a52b81f7a6ca4b3745dc8118dc828b944c902c | technical strategy |
| spec.md | 47383843e53f9a00b1384a16e2a5234fc8dce6e9 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | a270b77b83b65f8cc68e4177f0f40397fee19692 | design-record index |
| docs/architecture/design/872-test-guidance-split-by-reason-to-change.md | 9f82f4ba86324b02cef36a7612b32145793e7747 | design record |
| docs/architecture/implementation-evidence-in-test-plan.md | 24ac0aab6be789e1a5f02687e76ee5e673b31c0f | design record (level 2, named by plan.md §Design records) |
| research.md | 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d | planning evidence |
| data-model.md | acf87d75e49edb51eb0ff498e9e7bb8507c2ad7e | planning evidence |
| quickstart.md | ed6342fd137a6275854b359e8355c09930305a6b | planning evidence |
| contracts/implementation-section.md | 4b8ee6d32d738e713ee779fafc96e923ab8c35d7 | contract |
| test-plan.md | a95b9e02033f924f7c5db6f723c7dd6e829d60ce | test plan |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf | accepted record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted record |
| wfctl/agents/skills/test-planning/SKILL.md | 923c72a3683c299c57ea78140ced41423180633d | existing code inspected |
| wfctl/agents/skills/test-planning/references/plan-contract.md | aa4e3ea9d2175be609a96e59f80718b1fb002f35 | existing code inspected |
| wfctl/agents/skills/test-planning/examples/localized-bug.md | f5793f296c9bbf8cb74fc3a1dc1777b33e72b2a7 | existing code inspected |
| wfctl/agents/skills/test-planning/examples/cross-boundary-feature.md | 4020bb08af009963ced586374c932b865d376ee9 | existing code inspected |
| wfctl/agents/skills/clean-code/references/tests.md | 9b90443f1e4d69c1c6236a7a02dd109e62da9f64 | existing code inspected |
| wfctl/agents/skills/design-passes/SKILL.md | 91b36324a8c86f030b04d1277aa1020d1427e558 | existing code inspected |
| wfctl/agents/commands/speckit.implement.md | 1fbcf4b146c2c0c28e25b3468648f589d0f52310 | existing code inspected |
| tests/test_test_planning_skill.py | e624a70f45fa0b60e218fdf8ac0ae6725e69b6c3 | existing code inspected |
| plan-review.plan.md | f84e11f969c6464ef43fb80e587af6adbfa5892a | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md` row
- Changed since the earlier report: `plan.md §Technical Context` (Scale/Scope),
  `§Source Code` (the test-planning, clean-code, design passes, implement
  wrapper, and new `/plan-review` rows), `§Implementation order` (rewritten
  around a stub reference), and the new `§Running tests` and `§Sub-features`.
  Reviewed together with `quickstart.md`, `data-model.md`, and the design
  record's `§Verification`, which describe the same order and section shape
- Inputs whose identity changed, each re-read in full with the whole of
  `plan.md` reviewed against it: `spec.md` (FR-001, FR-003, FR-011, FR-013,
  FR-018 revised; FR-019 to FR-022 added), `contracts/implementation-section.md`
  (placement, `Case evidence` and `Gaps` subsections, rules 2, 9, 10), and
  `test-plan.md` (O1, O2, O17 revised; O18 to O24 and C15 to C19 added)
- Every other input row matches its file now
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (including the test plan read
  with the verification lens against the spec)
- Conditional lenses: security and reliability did not apply, since the change
  is Markdown guidance plus tests that read it, adds no gate, and crosses no
  trust boundary
- Existing code inspected: the step headings of
  `wfctl/agents/skills/design-passes/SKILL.md` (step 5 refactors, step 6 hands
  off), every `Fails before` mention under `wfctl/`, `docs/architecture/`, and
  `tests/` (only `plan-contract.md`, `test-planning/SKILL.md`, and
  `speckit.implement.md` define it, and the examples already mark new cases
  `yes`), `wfctl/agents/commands/plan-review.md §5` item 6, and a search showing
  no Python under `wfctl/` reads the test plan's section order
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 3

No BLOCKER findings identified in this review. All ten earlier findings are
fixed. The three new MINOR findings are loose ends the revisions left in
artifacts that weren't revised with them: the quickstart, SC-001, and the
design record still describe following the installed reference for each test
(PR-011), the data model names the old `Cases` subsection (PR-012), and O5 in
the test plan doesn't carry the fixtures and test data FR-011 now lists
(PR-013).

## Findings

### PR-001: This branch commits its tests before the reference they are meant to follow exists

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Implementation order` steps 1 and 2: a stub `implementing-the-plan.md` holding only its title is committed first, so the tests that read it fail on their assertions, and every other file the tests read already exists
  - `test-plan.md §Cases` C9: says the tests were committed against the contract while the reference was a stub
- Finding: The order no longer produces a `FileNotFoundError` failure, and the test plan states how C9 relates to tests written before the reference was filled. The wording that still assumes the installed reference is followed for each test is carried as PR-011.
- Why it matters: The branch's own evidence now meets FR-004.
- Suggested response: Fixed by `plan.md §Implementation order`.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-002: A recorded failing commit stops resolving after a rebase, and the guidance says nothing about it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-019`: re-record each affected commit after a history rewrite, and say where a squash-merged branch's commits are found
  - `contracts/implementation-section.md §Rules` 9: rerun each affected test at its new commit; after a squash merge, find the commits through the PR, such as `refs/pull/<n>/head`
  - `test-plan.md` O19, C17
- Finding: The rewrite and squash cases each have a rule, a requirement, and a case.
- Why it matters: SC-004's check now has a defined answer for a dangling id.
- Suggested response: Fixed by FR-019 and contract rule 9.
- Corroborated by: adversarial implementation and verification

### PR-003: The no-spec route has no step after the code that finishes the Implementation section

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-018`: the section is finished before step 6 of the design passes hands off on the no-spec route
  - `plan.md §Source Code`: `design-passes/SKILL.md` step 5 finishes the gap analysis and `Implementation` before step 6
  - `contracts/implementation-section.md §Rules` 10; `test-plan.md` O17, C15
  - `wfctl/agents/skills/design-passes/SKILL.md`: step 5 is Refactor and step 6 is Hand off, as the plan assumes
- Finding: The no-spec deadline is named, placed in a file the plan edits, and has a case.
- Why it matters: Both routes now have a point after the code where the section is complete.
- Suggested response: Fixed by FR-018 and the design passes row in `plan.md §Source Code`.
- Corroborated by: requirements and traceability

### PR-004: `Fails before` means "regression" in the contract and "every new case" in this feature

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-003`: `Fails before` means "expected to fail on the code before the change", and the contract, `test-planning/SKILL.md`, and the implement wrapper state the same meaning
  - `plan.md §Source Code`: the three files each carry "`Fails before` meaning"
  - `contracts/implementation-section.md §Rules` 2; `test-plan.md` O18, C16
  - A search of `wfctl/`, `docs/architecture/`, and `tests/` finds no other definition of the column; `examples/cross-boundary-feature.md` and `examples/localized-bug.md` already mark new cases `yes`
- Finding: The plan decides the column is redefined and lists every file that defines it.
- Why it matters: The planner and implementer now read one rule.
- Suggested response: Fixed by FR-003 and the three rows in `plan.md §Source Code`.
- Corroborated by: architecture and boundaries, adversarial implementation and verification

### PR-005: The examples record real changes whose history can't supply the evidence FR-013 asks of them

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-013`: the examples show the section "as illustrations"; `§FR-021`: marked illustrative, with placeholder commit ids that can't be mistaken for real ones
  - `plan.md §Source Code` and `§Implementation order` step 4: the examples gain an `Implementation` section marked illustrative, with placeholder ids
  - `test-plan.md` O21, C10
- Finding: The plan chooses the illustrative framing, and a case checks it.
- Why it matters: No example will present invented ids as a real change's record.
- Suggested response: Fixed by FR-021 and the examples row in `plan.md §Source Code`.
- Corroborated by: adversarial implementation and verification

### PR-006: "After Assessment" and "last, after Open clarifications" describe the placement two ways

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-001`, `test-plan.md` O1, and `contracts/implementation-section.md §Placement and ownership` all say last, after `Open clarifications`
  - `plan.md §Source Code`: `wfctl/agents/commands/plan-review.md` 5.6 places a missing `Assessment` before `Open clarifications`; `test-plan.md` O24, C19
- Finding: The placement reads one way everywhere, and the `/plan-review` fallback no longer lands after `Implementation`.
- Why it matters: Agents writing a plan by hand follow the prose, which now agrees with the pinned tuple.
- Suggested response: Fixed by FR-001, the contract, and the `/plan-review` row.
- Corroborated by: architecture and boundaries

### PR-007: The test plan leaves SC-004, FR-002's last-run commit, and two edge cases without a case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O23 and C18: check out one recorded failing commit and see the recorded line (SC-004)
  - `test-plan.md` C2: names "the commit a case last passed at" (FR-002)
  - `test-plan.md` O19, O20, C17: the squash and sub-feature edge cases, through FR-019 and FR-020
- Finding: Each gap the earlier review named now has an obligation and a case.
- Why it matters: The walkthrough can no longer pass with ids nobody tried.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: requirements and traceability

### PR-008: Two sub-features in one wave write the same parent plan, with no rule for it

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-020`; `plan.md §Sub-features`; `contracts/implementation-section.md §Placement and ownership`: each sub-feature writes only its own cases' rows and stores the spec folder before the next wave starts
- Finding: The writer rule and the store order are stated.
- Why it matters: Rows keyed by case id and written only by their owner don't overwrite each other.
- Suggested response: Fixed by FR-020 and `plan.md §Sub-features`.
- Corroborated by: architecture and boundaries

### PR-009: The contract's example shape nests `##` and `### Cases` headings inside the section

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `contracts/implementation-section.md §Shape`: the subsections are `Case evidence` and `Gaps`, and the fenced example shows the line and the two tables "without the heading lines"
- Finding: The fence carries no heading for `_section` or `_subsection` to stop at, and the subsection name no longer repeats the plan's `Cases`.
- Why it matters: C2's test can read the whole section.
- Suggested response: Fixed in the contract. `data-model.md` still uses the old name (PR-012).
- Corroborated by: adversarial implementation and verification

### PR-010: Focused feedback, regression runs, and `wfctl verify` from the issue's handoff are neither planned nor ruled out

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-011`: the craft reference covers fixtures and test data and run cadence; `§FR-022`: running tests reuses `wfctl verify --light` and the full `wfctl verify`, and adds no run step
  - `plan.md §Running tests` and the `tests.md` row in `§Source Code`
- Finding: The issue's run cadence and regression checks are placed: general terms in the craft reference, wfctl commands in `AGENTS.md` and the wrapper.
- Why it matters: The issue's acceptance list now reads against a stated answer.
- Suggested response: Fixed by FR-011, FR-022, and `plan.md §Running tests`.
- Corroborated by: requirements and traceability

### PR-011: SC-001, the quickstart, and the design record still say the installed reference is followed for each test

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Implementation order` steps 1, 2, and 5: the tests are written and committed while the reference is a stub, and the skills are installed only at step 5
  - `spec.md §SC-001`: "Following the installed guidance on this branch's own implementation, every new test case has a recorded failing commit"
  - `quickstart.md` steps 1 and 2: install first, then "Follow `implementing-the-plan.md` ... for each new test task, write the test, run it, see an assertion failure, commit"
  - `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md §Verification`: "confirm the agent reads `implementing-the-plan.md` before its first test task"
- Finding: The plan and C9 say plainly that this branch's tests follow the contract while the reference is a stub. SC-001's wording, the quickstart's first two steps, and the design record's verification line still describe the old order, in which the installed reference is read before the first test. What SC-001 measures (an assertion failure recorded for every new case) is still reachable.
- Why it matters: A reader checking SC-001 or the record's verification against the walkthrough finds the agent never read the filled reference before its tests, and has only C9's note to say that was intended.
- Suggested response: Reword SC-001 to "following the evidence contract", reorder the quickstart to match `plan.md §Implementation order`, and say in the PR body that the design record's verification line was met for the gap analysis only, or amend the record while it is still proposed.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-012: The data model still names the `Cases` subsection the contract renamed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md` entity table: "`test-plan.md` § Implementation › Cases"
  - `contracts/implementation-section.md §Shape`: the subsections are `Case evidence` and `Gaps`
- Finding: The fix for PR-009 renamed the subsection in the contract, and `data-model.md` was not revised with it.
- Why it matters: Two planning artifacts name the same subsection two ways, and the old name is the one that collides with the plan's own `Cases` section.
- Suggested response: Change `data-model.md` to `§ Implementation › Case evidence`.
- Corroborated by: architecture and boundaries

### PR-013: O5 doesn't carry the fixtures and test data FR-011 now requires

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-011`: the craft reference covers "level selection, assertions, fixtures and test data, test doubles, isolation, determinism, run cadence ..., and coverage as a diagnostic"
  - `test-plan.md` O5: lists level selection, assertions, doubles, isolation and determinism, and coverage; O22 adds run cadence; no obligation names fixtures and test data
  - `test-plan.md` C5: "names each craft topic, run cadence included"
- Finding: FR-011 gained fixtures and test data, and the obligation that traces FR-011 wasn't updated, so C5's "each craft topic" doesn't say whether fixtures are among them.
- Why it matters: A test written to O5's list passes with no fixtures topic in `tests.md`, which is the omission PR-010 raised.
- Suggested response: Add fixtures and test data to O5's expected outcome and name it in C5.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Source Code (plan-contract.md, plan-review.md); contract §Placement | covered |
| FR-002 | contract §Rules 5 | covered |
| FR-003 | plan.md §Source Code (SKILL.md, plan-contract.md, speckit.implement.md); contract §Rules 2 | covered |
| FR-004 | research.md §R3; contract §Rules 2; plan.md §Implementation order step 1 | covered |
| FR-005 | plan.md §Source Code (implementing-the-plan.md) | covered |
| FR-006 | research.md §R5; contract §Rules 4 | covered |
| FR-007 | contract §Rules 6 | covered |
| FR-008 | research.md §R4 | covered |
| FR-009 | contract §Rules 8; record §Decision | covered |
| FR-010 | plan.md §Source Code | covered |
| FR-011 | plan.md §Source Code (tests.md) | covered; test plan gap PR-013 |
| FR-012 | plan.md §Technical Context, §Constitution Check | covered |
| FR-013 | plan.md §Implementation order step 4 | covered |
| FR-014 | research.md §R6; plan.md §Source Code (source-map.md) | covered |
| FR-015 | plan.md §Implementation order step 6 | covered |
| FR-016 | research.md §R4; contract §Rules 7 | covered |
| FR-017 | contract §Rules 3 | covered |
| FR-018 | plan.md §Source Code (speckit.implement.md, design-passes); contract §Rules 10 | covered |
| FR-019 | contract §Rules 9 | covered |
| FR-020 | plan.md §Sub-features; contract §Placement | covered |
| FR-021 | plan.md §Source Code (examples), §Implementation order step 4 | covered |
| FR-022 | plan.md §Running tests | covered |
| SC-001 | plan.md §Implementation order steps 1, 2, 5 | PR-011 |
| SC-002 | plan.md §Implementation order step 4 | covered |
| SC-003 | plan.md §Technical Context | covered |
| SC-004 | plan.md §Implementation order step 5; quickstart.md step 4 | covered |

## Assumptions challenged

- The `/plan-review` 5.6 edit is in scope. No requirement names it; it is
  traced to the earlier review's PR-006 through the contract's placement rule
  and O24. It is a one-line change to where a missing heading goes, and is
  stated in `plan.md §Source Code`, so it is not filed as a finding.
- Two sub-features in one wave edit only their own rows, so concurrent edits to
  one file don't lose a row. Stated in `plan.md §Sub-features` and not
  verified, which is acceptable since this feature isn't decomposed.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The implementation order now names the FR-004 trap it avoids and the one
  file that needs a stub, and says every other file the tests read exists.
- `Fails before` is redefined in one place in the spec and every file that
  defines it is listed for the edit; the existing examples already use the new
  meaning, so nothing else moves.
- "No new gate" still holds: FR-022 reuses `wfctl verify`, and `§Running tests`
  keeps wfctl commands out of the craft reference.
- The test plan traces every FR-001 to FR-022 and every success criterion to
  an obligation.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

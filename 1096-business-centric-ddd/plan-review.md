# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b80bc0d758e4ba059d722a16af07bc604086bcf5 | technical strategy |
| spec.md | 0d116cd48dd25788f74e4a594d4ae30c845596e1 | requirements |
| design.md | 4ab987e2e923e88a6ac9f773ae57b7bdfa0774bf | design-record index |
| .specify/memory/constitution.md | absent | constitution |
| test-plan.md | 43a8268c862fb387278181966a1d0914551cb2c1 | test plan |
| testing-review.md | 1a25ab9d206f52f146f4fa008943d8b50f6f5557 | testing review |
| scans/clarify.md | 2f40b121c7d2ba0798b2a912d8d21ee5000f3ed8 | planning evidence |
| exceptions/design-method/brainstorm.software-design.md | 37301b31e50221429b00fde3aa073647a7bc23a9 | level-3 answer |
| docs/architecture/level-2-routes-by-what-is-contested.md | bfb91a8c69134dc29180e24e83dcd44dbd25c1ad | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | design record |
| wfctl/agents/skills/model-the-domain/SKILL.md | bff590026f81a6ad51d2409f3deb3ade3501221f | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/domain-model-template.md | bb8b3fc618d64f2ec9e24a4b1c17eb37e63822cc | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/references/process.md | 0a9c07ac6b9d7cd89fba320bff795619a3713600 | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/references/visual-language.md | 448bec975fd4be0423862d63bf42185d2dc9e639 | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/references/evidence.md | 39bfcce4f95717feaac8605d71c4517d8611273c | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/references/source-map.md | ee3f1b5558393ed52a6df7963d3d2b7bf1f3de5a | text the plan edits or sits beside |
| wfctl/agents/skills/model-the-domain/references/ddd-heuristics.md | 666f284fe5ad3576b8c810e01b07aee502b6962a | text the plan edits or sits beside |
| docs/architecture/domain/wfctl.md | fcb4c760eae52fb005b42cac9d3e88963498f8af | existing practice the plan cites |
| wfctl/arch/_contexts.py | e84585773ef3b21fadcd5574c63a7907afa35b34 | code the plan describes |
| plan-review.plan.md | a0751a648018d12321704838dd8e4b213137c0a6 | base of this re-review |
| wfctl/agents/skills/design-levels/SKILL.md | 0aeaa1cf55d85975618e180ca6d350e95c66a190 | text the record describes |
| wfctl/agents/skills/speckit-brainstorm/SKILL.md | 63156e6e9c25ffd28694326e45939400225a5fd7 | text the record describes |

## Review scope

- Scope: the first work package of #1096 only, under its proportionality constraint
- Changed since the earlier report: `plan.md` §The text (`process.md`,
  `evidence.md`, `source-map.md`, the routing record) and §Verification,
  `spec.md`, `test-plan.md`, `testing-review.md`, and the routing record. The
  whole of `plan.md` was reviewed against the changed inputs
- Lenses: requirements and traceability, architecture and boundaries, adversarial
  implementation and verification, verification and evidence, scope and simplicity
- Conditional lenses: security and reliability did not apply, since the change
  edits guidance text, one record, and tests, and touches no trust boundary
- Existing code inspected: `wfctl/arch/_contexts.py`, and the shipped skills that
  read the domain page
- Reviewers: the lenses above, run in sequence by one agent. The testing review
  has no open findings, so none is carried as new. Its TR-010 was found and fixed
  between the two plan reviews

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 2

No BLOCKER findings identified in this review. Of the 19 earlier findings, 18 are
fixed. PR-010 stays open because the routing record's reworded claim misses that
brainstorm reads the model. PR-020 and PR-021 are new, and both come from the
fixes.

## Findings

### PR-001: TR-001, no case checks what the routing record claims

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O7: "The routing record passes wfctl's acceptance checks"; C7 only runs `wfctl arch check-accept`
  - `spec.md §FR-010`: the record must keep its decision, name its context, and "make no claim the code contradicts"; User Story 4 scenario 2 has no obligation
  - Now: `test-plan.md` O11 and C11 check the Decision against `main`, the `governs` field, each factual claim against the code, and the given-up parts against #464
- Finding: No case compares the record's claims with the code, its Decision with the copy on `main`, or its list of given-up parts with #464's.
- Why it matters: C7 can pass while the record still holds an outdated claim. PR-010 is one: the dry run passes today with it in place.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-001), requirements and traceability

### PR-002: TR-002, C5 can pass before the template changes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O5 and C5: the case covers only that the names survive an `Amended` line
  - `spec.md §FR-008`: "The template MUST offer an optional `Amended` line"
  - Now: `test-plan.md` O5 says the shipped template offers the line, and C5 fills in the template's own line
- Finding: A test that adds the line itself passes before the change.
- Why it matters: It never fails first, and it misses a template without the line.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-002)

### PR-003: TR-003, no case shows that a question leads to the right sketch

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C2 and C8
  - `spec.md` User Story 2 scenario 1: the consistency question picks the Aggregate sketch
  - Now: `test-plan.md` O2 and C2 pair each question with its sketch, the consistency question included
- Finding: C2 shows that each sketch has a row, not that the question beside it is the right one.
- Why it matters: A table with two questions swapped passes.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-003)

### PR-004: TR-004, O8 and O9 leave out parts of the scenarios they trace

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O8 and O9
  - `spec.md` User Story 1 scenarios 1 - 2, User Story 3 scenarios 1 - 2, and SC-002
  - Now: `test-plan.md` O8 and O9 now name the missing parts, and C9 and `plan.md §Verification` have the person say yes to the rename
- Finding: The outcomes omit consumer handling, the Context Map entry, no sketch, the `Last checked against the code` line, and the `Amended` line.
- Why it matters: A walkthrough judged on them passes when those parts are missing.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-004)

### PR-005: TR-005, O10 and C10 cover only part of FR-011

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10 and C10 read only the skill folder's `--stat`
  - `spec.md §FR-011`: "no reference file, pipeline step, gate, or required output"
  - Now: `test-plan.md` O10 names all four parts of FR-011, and C10 reads the whole branch diff
- Finding: A step or gate sits outside that folder, and `--stat` doesn't show a newly required output.
- Why it matters: This is the proportionality constraint of #1096, and a breach would go unnoticed.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-005)

### PR-006: TR-006, no obligation traces SC-001

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` has no row for SC-001
  - `spec.md §SC-001`: one named home per topic, and no topic has two
  - Now: `test-plan.md` O12 and C12 look up each of the five topics
- Finding: No case looks for the same guidance in a second file.
- Why it matters: Duplicate guidance drifts. PR-017 shows overlap already in the draft.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-006)

### PR-007: TR-007, no case covers a repository with no domain page

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O4 and C9
  - `spec.md §Edge Cases`: with no domain page, "the maintenance text asks for nothing"
  - Now: `test-plan.md` O4, O9, and C9, and the fourth case in `plan.md §Verification`, cover a repository with no page
- Finding: Every C9 case starts from a page.
- Why it matters: Text that makes an agent create a page would pass.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-007)

### PR-008: TR-008, C1 and C4 name only part of O1 and O4

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C1 and C4 against O1 and O4
  - Now: `test-plan.md` C1 and C4 cover every part of O1 and O4, and both obligations list their parts
- Finding: C1 omits what an event records, the contract, and the broker line. C4 omits what needs a person.
- Why it matters: Tests written from the Cases table could leave those out.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-008)

### PR-009: TR-009, the completion criteria name no check that runs

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`
  - `spec.md §Validation Strategy` lists `wfctl doctor` and `wfctl verify`
  - Now: `test-plan.md §Completion criteria` names `wfctl verify` and `uv run wfctl doctor`
- Finding: The criteria leave out both commands.
- Why it matters: They read as met before the required checks have run.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: testing review (TR-009)

### PR-010: The routing record still makes a claim the code contradicts

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `docs/architecture/level-2-routes-by-what-is-contested.md §Considered`, lifecycle sub-step, as reworded in `dd08207a`: "no pipeline step reads the model itself today"
  - `wfctl/agents/skills/design-levels/SKILL.md §Level 2`: "Before choosing a method, read ... the domain model under `domain/`"
  - `wfctl/agents/skills/speckit-brainstorm/SKILL.md` invokes `design-levels`, so the brainstorm step reads the model
  - `plan.md §The routing record`: the claim "is corrected"
  - `spec.md §FR-010`
- Finding: The header half of the claim is now right. The other half is still wrong, since brainstorm reads the model at level 2. The wording follows this review's first suggestion, "no step reads the model's language", which missed that read.
- Why it matters: FR-010 still isn't met, and the maintainer would be asked to accept the record with the claim in it.
- Suggested response: Say that brainstorm reads the model at level 2, and no step after it, such as `specify`, reads the model's language. The bullet's argument is about what is downstream, so it still holds.
- Corroborated by: requirements and traceability; C11 in `test-plan.md` would find it later

### PR-011: The maintenance text lets a change of meaning skip the round that decides it

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §The text`, `evidence.md` draft item 1: when a change alters what a term, rule, or relationship means, "update the entries it affects", with no person and no round
  - `wfctl/agents/skills/model-the-domain/SKILL.md §When to use`: "A bug fix that changes what a modeled term means belongs here"
  - `SKILL.md` step 8 and §Authority: a contradiction doesn't "quietly edit the model", and "Never invent domain truth"
  - `references/evidence.md §What reopens a model`: a policy change or a change of ownership reopens it
  - `docs/architecture/domain/wfctl.md` `Amended` line: the user agreed to ownership changes, not only to context names
  - Now: `plan.md §The text`, `evidence.md` item 1, now has a round decide the new meaning before the page is updated. PR-020 covers the case where it's already decided
- Finding: Item 1 reads as permission to edit the meaning on an accepted page directly. The closing paragraph covers only a contradiction nobody decided on, and item 2 asks a person only about names.
- Why it matters: An agent can change an accepted rule or relationship alone by following the new text, and the section right above says the same change reopens the model.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-012: `process.md` §2 still tells every round to sketch

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `references/process.md §2` step 8: "Sketch the behavior and the boundaries."
  - `plan.md §The text`, `SKILL.md` edit: changes only the Explore cell, "so the table doesn't require a drawing the new guidance says to skip"
  - `spec.md` User Story 2 scenario 2: "it draws nothing"
  - Now: `plan.md §process.md §2, step 8` makes the sketch conditional and points to `visual-language.md`
- Finding: Every depth but Review always runs §2, and its step 8 has no condition. The plan removes the requirement from the table and leaves it in the steps the table points to.
- Why it matters: An agent following the round draws two sketches for a question a sentence answers.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: adversarial implementation, scope and simplicity

### PR-013: Two meanings of "event" in one round

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `references/process.md §2` step 4: "events as facts that have happened", and the scenario field "Outcome and events"
  - `domain-model-template.md §Scenarios`: "and <events> happen"
  - `plan.md §The text`, `process.md` draft: "If nothing reacts to the fact, it's a state change, and it needs no event"
  - `spec.md` User Story 1 scenario 3: "no event is added"
  - Now: `plan.md §The text`, `process.md` §4, now says section 2's events are facts in the story, and the model keeps only the ones something reacts to
- Finding: §2 and the template record every outcome as an event, and the new §4 text says a fact nothing reacts to isn't one. Nothing relates the two.
- Why it matters: One agent deletes scenario events that have no consumer, and another gives every scenario event the full contract. The second is the extra work the issue rules out.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: adversarial implementation

### PR-014: The control case never reaches the event guidance

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Verification`: the control is "a nickname field on a profile", expecting "no model document"
  - `SKILL.md §Does this capability earn it?` sends data entry with few rules away from the method
  - `spec.md` User Story 1 scenario 3: the agent "runs the same depth" and adds no event
  - `test-plan.md §Cases` C8
  - Now: `plan.md §Verification` now uses a note on an unconfirmed booking, inside a capability that earns a Tactical round
- Finding: The skill turns the nickname case away before any round starts, so §4 and the sketch table are never read.
- Why it matters: SC-002 passes whatever the new text says, and the main risk, an event for every fact, goes untested.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: verification and evidence

### PR-015: An event that crosses a context needs a section the Tactical depth skips

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §The text`, `process.md` draft: "Put it on the Context Map"
  - `SKILL.md §Select the depth`: Tactical runs sections 1–2 and 4–6, not §3
  - `references/process.md §3` already asks about ordering, duplication, and partial failure for each relationship
  - Now: `plan.md §The text`, `process.md` §4, sends a crossing event to section 3's relationship questions for that one crossing
- Finding: §3 holds the relationship questions, and they overlap the new delivery questions.
- Why it matters: An agent either adds an arrow with no relationship behind it, or answers the same questions twice.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: architecture and boundaries

### PR-016: Out-of-order delivery is missing from the source map row and the walkthrough

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-003` and User Story 1 scenario 1 name out-of-order events
  - `plan.md §source-map.md` item 1: "late, repeated, or lost ones"
  - `plan.md §Verification`, first case: "late, repeated, and lost delivery"
  - Now: `plan.md §source-map.md` item 1 and the first case in `plan.md §Verification` both name out-of-order events
- Finding: The draft `process.md` text covers order, and these two places don't.
- Why it matters: The walkthrough could pass without the ordering answer.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: requirements and traceability; related to PR-004

### PR-017: Two topics have two homes, against SC-001 as written

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `spec.md §SC-001`: "no topic has two"; `spec.md §Clarifications` puts departures in `source-map.md` and the routing record
  - `SKILL.md §Does this capability earn it?`, last paragraph: already says when to set `State` to `accepted`, how to write each name, and that wfctl reads names only from an accepted page
  - `plan.md §The text`, `evidence.md` draft "Which lines wfctl reads" repeats the last rule and leaves out the name format
  - Now: `spec.md §SC-001` gives departures two homes that don't overlap, and the `evidence.md` draft points to `SKILL.md` for the name format. PR-021 covers the new wording's last sentence
- Finding: Departures are split on purpose, which SC-001 doesn't allow for. The header rule is stated in two files.
- Why it matters: The SC-001 check that PR-006 asks for would fail, and a context renamed from the new text alone could get a name `names` drops.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: architecture and boundaries; related to PR-006

### PR-018: "List the ones that still use the old name" doesn't say where

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §The text`, `evidence.md` draft item 2
  - `wfctl/arch/_contexts.py`, `select`: a record naming something off the page binds every branch, and a branch listing an unknown name gets every record
  - Now: `plan.md §The text`, `evidence.md` item 2, says to list the records in the PR body and that wfctl prints such a record on every branch, which matches `binds_every_change`
- Finding: The text doesn't say where the list goes or what the old name does until it's changed.
- Why it matters: The list may land on the page, or nowhere.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: adversarial implementation

### PR-019: C3 compares against a constant the code doesn't have

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P4: the list is "compared with the constants in the code"
  - `wfctl/arch/_contexts.py`: `_CONTEXTS` and `_OUTSIDE` are constants, while `State` and `accepted` are literals in `_accepted_pages`
  - `plan.md §Summary`: "No wfctl code changes"
  - Now: `test-plan.md` O3, C3, and P4 now compare the text with what the context reader returns for `accepted` and `reflects accepted records`
- Finding: The `State` line and its required value can't be compared with a constant.
- Why it matters: The test could skip the line that turns the other two off.
- Suggested response: None. Fixed as the last evidence line says.
- Corroborated by: verification and evidence

### PR-020: The maintenance text asks for a round even when the meaning is already decided

- Priority: MINOR
- Category: Scope Expansion
- Status: open
- Evidence:
  - `plan.md §The text`, `evidence.md` item 1: if a change alters what a term means, "run a round to decide the new meaning"
  - `wfctl/agents/skills/model-the-domain/SKILL.md §When to use`: "Not for work whose language and boundaries an accepted record or spec already settles"
  - `plan.md §Verification`, third case: "a term's decided meaning changes", expecting only a page update
- Finding: The fix for PR-011 has no exception for a meaning a record or spec already settled.
- Why it matters: An agent following the text runs a second round to update a page, which is the repeated work #1096 rules out.
- Suggested response: Add "unless an accepted record or spec already settles it" to item 1.
- Corroborated by: architecture and boundaries, scope and simplicity

### PR-021: Two mentions in the skill don't point to their topic's home, as the revised SC-001 requires

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §SC-001`: "Any other file that mentions a topic points to its home"; `test-plan.md` O12 checks "every other mention"
  - `references/ddd-heuristics.md §Tactical building blocks`: the Domain Event row has no pointer to `process.md` §4
  - `SKILL.md §Does this capability earn it?`: "wfctl reads names only from an accepted page", with no pointer to `evidence.md`
  - `plan.md §The text` edits neither place
- Finding: The plan leaves both mentions as they are.
- Why it matters: C12 fails as written once the text is in place.
- Suggested response: Narrow SC-001 and O12 to files that repeat a topic's guidance, or add the two pointers. The first adds no text to the skill.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §The text, process.md | covered |
| FR-002 | plan.md §The text, process.md | covered |
| FR-003 | plan.md §The text, process.md | covered |
| FR-004 | plan.md §The text, process.md | covered |
| FR-005 | plan.md §The text, visual-language.md | covered |
| FR-006 | plan.md §The text, evidence.md | covered; matches the code |
| FR-007 | plan.md §The text, evidence.md | covered; PR-020 |
| FR-008 | plan.md §The text, domain-model-template.md | covered |
| FR-009 | plan.md §source-map.md | covered |
| FR-010 | plan.md §The routing record | PR-010 |
| FR-011 | plan.md §Technical Context | covered |
| SC-001 | plan.md §Constitution Check | PR-021 |
| SC-002 | plan.md §Verification | covered |
| SC-003 | plan.md §Technical Context | covered; the drafts are under 100 lines |
| SC-004 | plan.md §Verification | covered; the dry run passes |

## Assumptions challenged

- The routing record's claims now match the code. Stated in `plan.md §The
  routing record`, and PR-010 shows one that doesn't.
- wfctl reads only three header lines of the page. Checked in
  `wfctl/arch/_contexts.py`, and it holds.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The full draft text is in the plan, so it can be checked before any file changes.
- The control case now reaches the event guidance, so it can show an event named
  where none is needed.
- The event text keeps brokers and Event Sourcing out, and sends delivery
  qualities to `architecture-design`.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.

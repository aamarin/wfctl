# Testing review: Finish the domain-modeling skill comparison

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | c12cec7bf4648b838e8c017205ae1d323067d7c0 | test plan |
| design.md | 4ab987e2e923e88a6ac9f773ae57b7bdfa0774bf | design |
| spec.md | 0d116cd48dd25788f74e4a594d4ae30c845596e1 | requirements |
| plan.md | b80bc0d758e4ba059d722a16af07bc604086bcf5 | implementation plan |
| issue #1096 | cd08704f06d8e3adcc29b0b38b693dedca6b709d | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 863cc05d991fe05ecbd213a2e570ec04e0ea0977
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O7, C7
- Evidence: At the first review, test-plan.md § Obligations O7 gives FR-010 the outcome "The routing
  record passes wfctl's acceptance checks", and C7 only runs `wfctl arch
  check-accept`. spec.md FR-010 says the record must "keep its decision, name
  the context it governs, and make no claim the code contradicts". User Story 4
  scenario 2 says "each part given up from the draft is listed with its owner,
  and no claim contradicts the code", and no obligation names that scenario.
- Why it matters: `check-accept` says what accepting the record would refuse.
  The plan gives no case that compares the record's claims with the code or its
  list with the draft, so C7 can pass while the record still holds the kind of
  outdated claim this change exists to remove.
- Response: Fixed. test-plan.md O11 and C11 compare the record's Decision with
  `main`, its factual claims with the code, and its list of parts given up with
  #464. TR-010 covers the one clause of FR-010 that fix left out.

### TR-002 · MAJOR · fixed

- About: O5, C5
- Evidence: At the first review, test-plan.md § Obligations O5 says only that a page with an
  `Amended` line "gives wfctl the same context names as one without". spec.md
  FR-008 also says "The template MUST offer an optional `Amended` line".
  test-plan.md § Cases marks C5 `yes` under Fails before, while design.md says
  "An extra `Amended` header line doesn't affect the reader".
- Why it matters: a test that adds the line itself passes before the template
  changes, so it never fails first and doesn't notice a template without the
  line.
- Response: Fixed. test-plan.md O5 says the shipped template offers the line, and
  C5 fills in "the template's own `Amended` line".

### TR-003 · MAJOR · fixed

- About: O8, C8
- Evidence: At the first review, test-plan.md § Obligations O8 lists User Story 2 scenarios 1 - 2 as
  sources, and C8 is "a fresh agent models a case that needs an event and a
  control that doesn't". spec.md User Story 2 scenario 1 is a question about
  "what must stay consistent together", answered by the Aggregate sketch.
  Neither C8 nor the cases in plan.md § Verification ask it.
- Why it matters: C2 shows that each sketch has a row, not that a question leads
  to the right one. A table with two questions swapped would pass both cases.
- Response: Fixed. test-plan.md O2 traces User Story 2 scenario 1 and pairs the
  consistency question with the Aggregate sketch, and C2 checks each question
  against its sketch.

### TR-004 · MAJOR · fixed

- About: O8, O9
- Evidence: At the first review, test-plan.md § Obligations O8 expects only that the agent "names an
  event where one is needed, and none where it isn't". spec.md User Story 1
  scenarios 1 - 2 also expect the facts, the late, repeated, and out-of-order
  handling, and the Context Map entry, and SC-002 expects no sketch. O9 expects
  the agent to update the page and ask first. User Story 3 scenarios 1 - 2 also
  expect an updated `Last checked against the code` line, and the person's
  answer on an `Amended` line. plan.md § Verification lists most of the O8
  parts but neither of the O9 ones.
- Why it matters: a walkthrough judged on O8 and O9 passes when the agent names
  an event with no consumer handling, draws a sketch for the control, or records
  no acceptance.
- Response: Fixed. test-plan.md O8 names the facts, the consumer, the late,
  repeated, and out-of-order handling, the Context Map entry, and no new sketch
  for the control. O9 names `Last checked against the code` and the `Amended`
  line, and C9 has the person approve the rename.

### TR-005 · MAJOR · fixed

- About: O10, C10
- Evidence: At the first review, test-plan.md § Obligations O10 traces FR-011 as "No new file under
  the skill, and growth stays within the limit", and C10 reads the diff of the
  skill's folder only. spec.md FR-011 says the change adds "no reference file,
  pipeline step, gate, or required output".
- Why it matters: a step or gate would be added outside that folder, where C10
  doesn't look, and `--stat` doesn't show whether new text inside it requires
  an output.
- Response: Fixed. test-plan.md O10 names all four parts of FR-011, and C10 reads
  `git diff main...HEAD` for the whole branch.

### TR-006 · MAJOR · fixed

- About: Obligations, SC-001
- Evidence: At the first review, test-plan.md § Obligations has no row for SC-001. spec.md SC-001
  says "Each of the five topics in #1096's first work package has one named
  home, and no topic has two."
- Why it matters: C1 - C4 and C6 show in passing that a topic is in its file.
  None of them would notice the same guidance in a second file.
- Response: Fixed. test-plan.md O12 and C12 trace SC-001. spec.md SC-001 now gives
  departures two homes that don't overlap, and O12 uses that wording.

### TR-007 · MAJOR · fixed

- About: O4, C9
- Evidence: At the first review, test-plan.md § Obligations has no outcome for a repository with no
  domain page. spec.md § Edge Cases says "If a repository has no domain page,
  the maintenance text asks for nothing."
- Why it matters: every C9 case starts from a page, so maintenance text that
  makes an agent create one would pass.
- Response: Fixed. test-plan.md O4 and O9 trace the edge case, and C9 includes a
  repository with no page.

### TR-008 · MINOR · fixed

- About: C1, C4
- Evidence: At the first review, test-plan.md § Cases C1 names "when a fact earns a domain event and
  how delivery can fail", and C4 names when a page is updated or left alone. O1
  also covers what an event records, the cross-context contract, and no broker
  or Event Sourcing requirement, and O4 covers what needs a person.
- Why it matters: someone writing the tests from the Cases table alone could
  leave those parts out.
- Response: Fixed. test-plan.md C1 and C4 now cover every part of O1 and O4, and
  both obligations list their parts.

### TR-009 · MINOR · fixed

- About: Completion criteria
- Evidence: At the first review, test-plan.md § Completion criteria names the cases and the
  maintainer's acceptance, but no check that runs. testing-policy.md says
  "Every change passes the five commands in `wfctl.json`'s `verify` list", and
  spec.md § Validation Strategy lists `uv run wfctl doctor` and `uv run wfctl
  verify`.
- Why it matters: the criteria read as met before the checks the policy requires
  have run.
- Response: Fixed. test-plan.md § Completion criteria names `wfctl verify` and `uv
  run wfctl doctor`.

### TR-010 · MAJOR · fixed

- About: O11, C11
- Evidence: At the second review, test-plan.md § Obligations O11 traces FR-010 to the record's
  Decision, its factual claims, and the parts #464 gave up. spec.md FR-010 also
  says the record must "name the context it governs", and no obligation states
  that.
- Why it matters: wfctl reads a record with no `governs` field as one that
  applies to every change, so a missing field reads as a valid choice. C7 and
  C11 as written don't say to look for it.
- Response: Fixed. test-plan.md O11 says the record's `governs` field names
  `design-method`, and C11 checks the field.

## Disagreements

- spec.md SC-002 says the control produces "no sketch", and test-plan.md O8 says
  "no new sketch". The control is in the same capability as the booking event,
  so a sketch may already exist. This review reads the two as the same outcome.

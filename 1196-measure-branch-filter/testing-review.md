# Testing review: Measure counts only its own branch's events in a shared state folder

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 8f8f3a8913d9410f78d57e4f39ce8c6649756103 | test plan |
| issue #1196 | be5b0f28048c832b80e45186d14719df5efa79a1 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e | record |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 | record |
| docs/architecture/domain/wfctl.md | fcb4c760eae52fb005b42cac9d3e88963498f8af | domain model |
| exceptions/spec.md | a40dcf97ad687360a8c8ae57a8489438d18b5dbe | reason the spec was skipped |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: cross-references; requirement and risk coverage; expected outcomes; walkthrough rule; failure families P1, P2, P3, P4, P7; completion criteria

## Findings

### TR-001 · MAJOR · open

- About: O1, C1, P6
- Evidence: test-plan.md § Cases C1 has two branches log to one folder and then `wfctl measure` read it, so it starts from an empty measurement folder. The measure collector merges each read into the branch's stored records file (`_records.merge`), and a stored record is never dropped. A shared folder already measured before this change holds the other branch's installs and verify runs in that file. Issue #1196 criterion 1 says measure "lists only its own installs and verify runs".
- Why it matters: code that filters only the new read passes C1 and still lists the other branch's events on every branch that was measured before the fix, which is the case CodeRabbit raised.
- Response: add a case that runs measure once with the other branch's events stored, then again after the filter, and states the outcome for the stored records. No source states it, so move that outcome to `Escalations` with what the plan holds until it is answered.
- Decides: maintainer

### TR-002 · MAJOR · open

- About: O1, O2, P4
- Evidence: test-plan.md § Cases C2 shows the reader keeps the event, and § Failure families P4 names only the writer and the reader. No case covers the record id. `event_records` hashes the kept fields into each event's id so a stored event and its re-read stay one record. A `branch` field added to that hash re-ids every stored event that already carries one, such as verify.
- Why it matters: the stored copy and the re-read become two records, so a branch's installs and verify runs are counted twice after upgrade, and the plan's tests on fresh input all pass.
- Response: add a case that stores an event, re-reads it after the change, and shows one record.

### TR-003 · MAJOR · open

- About: O3, O4, C3
- Evidence: test-plan.md § Obligations O4 names review starts, sign-offs, and restarts, and C3 tests the no-branch rule on a bare event. Measure also reads `start`, `end`, `resume`, and `sign-off` events, which already carry a branch, and `pr-open`, which the tracker read builds with no branch and which doesn't come from the event log. No case shows any of them in a shared folder.
- Why it matters: a filter placed after the merge, or one that reads a missing branch as foreign, drops `pr-open` and the session intervals with no test failing.
- Response: add a shared-folder case showing the branch's own `start`, `end`, `resume`, and `sign-off` events and the open PR stay counted.

### TR-004 · MINOR · open

- About: Assumptions, P6
- Evidence: test-plan.md § Assumptions says run folders under `reviews/` "don't name a branch either" and the change leaves run records alone, while measure reads those folders by glob into the same summary as the filtered `review-start` events. P6 lists C1 and C3 only.
- Why it matters: in a shared folder the review figures can still mix branches after the fix, and the PR body wouldn't say so.
- Response: name this in `Escalations` or the completion criteria as a known remainder, so the PR body states it.
- Decides: maintainer

### TR-005 · MINOR · open

- About: O5, C3
- Evidence: test-plan.md § Cases marks C3 `Fails before: yes`, and C3 tests the new named rule function, so it fails before the change only because the function doesn't exist.
- Why it matters: the testing policy asks a failing test that reproduces the bug, and only C1 and C2 do. A reader could count C3 as a reproduction.
- Response: note in the C3 row that C1 is the reproduction and C3 fails by absence.

## Disagreements

E1 is the right shape: it names who decides and what the plan holds meanwhile, so the maintainer's handoff to implement the held rule without waiting is consistent with the plan. The reviewer raises no finding on it.

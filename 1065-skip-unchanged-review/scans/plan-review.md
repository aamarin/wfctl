# Plan review scan for #1065

## Review 2026-12-09T16:23Z

- Verdict: satisfied
- Reviewed: --- ---, plan.md cfdafda53f454a183c6a7bdcc4ef1277e0260e36, spec.md 0ef40a9f7e5e9f2f7c609e3f0e902bbec3d894a1, .specify/memory/constitution.md absent, design.md 480531d2eacfd39c0bc624beb6104a0e227e6ad0, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 366c1c977bf1d5f7cb0cec35d98f257ab17f6101, data-model.md 861004d53dd56606d0ed56d773197d9b1589d625, quickstart.md fa5d048b34533284d92af53a6ea6c473631df268, contracts/plan-review-command.md e0267aed059082f5747b1adfdaf56300eecfc81a, test-plan.md e98bf6aac1ec105e0301a0140f92d707bc1c470c, testing-review.md fb26ba198ccbdfece045a57090057d9f3923fb58
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 0 · MAJOR 6 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1065-skip-unchanged-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-008, PR-009, PR-010) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-011) |
| Testing adequacy | Outstanding (PR-001 to PR-007, carried from TR-001 to TR-007) |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- **PR-001, MAJOR, open.** TR-001: the command's sentence that a misfiring check "only ever chooses review" goes stale once a `done` pass can take the no-run outcome, and no case covers a false match. Stands because the test plan marks P5 `no`.
- **PR-002, MAJOR, open.** TR-002: C7 checks only the report's hash and the scan section count, so a run that starts the testing reviewer or rewrites `Assessment`, `testing-review.md` or the plan copy still passes.
- **PR-003, MAJOR, open.** TR-003: O7 reuses C10 and C11, which show only the test plan BLOCKER routing, so nothing shows revise on a match or review on a mismatch (FR-009, SC-004).
- **PR-004, MAJOR, open.** TR-004: an owed testing review has only a text check, and a `Testing adequacy` row deferred for any reason other than "no reviewer could start" has no case.
- **PR-005, MAJOR, open.** TR-005: E1 under `Escalations` still holds the review-on-request behavior, which contradicts O12 and the `answered:` line.
- **PR-006, MINOR, open.** TR-006: the sign-off outcome (O6) has no walkthrough.
- **PR-007, MINOR, open.** TR-007: C2's `Shows` cell leaves out O12.
- **PR-008, MAJOR, open.** A `done` pass reached by a sign-off can hold a report whose `## Reviewed inputs` table is missing or empty, so "every checked row matches" holds with nothing compared. Stands because the plan has no rule that an unreadable table counts as changed.
- **PR-009, MINOR, open.** The contract leaves three passages the no-run outcome contradicts: the "one of three modes" opening, "Neither is a reason to write nothing", and the "MUST consider the user input" line.
- **PR-010, MINOR, open.** `plan.md` counts 6 new tests and obligations O1 to O12, where the test plan has 7 new tests and O1 to O13, and research R1 leaves out the scan annotation case.
- **PR-011, MINOR, open.** A false match used to cost a revise instead of a review, and now it removes a review, with the reviewer's own table as the evidence. Stands because research doesn't say the cost grew.

## Review 2026-12-09T16:29Z

- Verdict: satisfied
- Reviewed: --- ---, plan.md 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4, spec.md ca94799f7766d2f293bd7243b5c1114997e96ff4, .specify/memory/constitution.md absent, design.md 480531d2eacfd39c0bc624beb6104a0e227e6ad0, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 8ae5cc38fb889c9f0c7d30bdab971217562695c8, data-model.md 861004d53dd56606d0ed56d773197d9b1589d625, quickstart.md 99474e96152c8e80b45381ff064fdaf1bfacaea5, contracts/plan-review-command.md c4cc7a135bd32c4e958fbbb4008e0c895bc6bdd3, test-plan.md eb9b075a0d155625f7c40f1488affc9106c98955, testing-review.md 6d6f54c45ad61f0dfdbdaeedc768d00b22506fcc, plan-review.plan.md cfdafda53f454a183c6a7bdcc4ef1277e0260e36 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 5 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1065-skip-unchanged-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-015, PR-016) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-011 fixed) |
| Testing adequacy | Outstanding (PR-005, PR-012 to PR-014, carried from TR-005, TR-008 to TR-010) |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- **PR-005, MAJOR, open.** TR-005: E1 under `Escalations` still reads as the held behavior, which the `answered:` line and O12 reversed. Stands because the plan contract says an answered entry stays as written, and the reviewer reads it as in force.
- **PR-012, MINOR, open.** TR-008: O9's `Cases` cell leaves out C17.
- **PR-013, MINOR, open.** TR-009: no walkthrough refines `test-plan.md` on a `done` pass and expects review.
- **PR-014, MINOR, open.** TR-010: the absent, gone, and malformed identity rules have no case, and on a `done` pass a misread of one skips a review.
- **PR-015, MINOR, open.** `plan.md`, `spec.md` Validation Strategy, and `quickstart.md` still say three walkthroughs, C7 to C9, where the test plan has four.
- **PR-016, MINOR, open.** `data-model.md`'s `Changed` and `Unchanged` definitions leave a report with nothing to compare unclassified.
- **PR-001 to PR-004, PR-006 to PR-011, fixed.** Fixed by FR-010, O14 and C15, the stronger C7, C16, C17, the O6 assumption, C2's `Shows` cell, the contract's three passages, the corrected counts, and research R5.

## Review 2026-12-09T16:55Z

- Verdict: satisfied
- Reviewed: plan.md 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4, spec.md de55f7bb88ca6b6ba0aac2dea5343e203c289741, .specify/memory/constitution.md absent, design.md 480531d2eacfd39c0bc624beb6104a0e227e6ad0, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 8ae5cc38fb889c9f0c7d30bdab971217562695c8, data-model.md 2413b322c57cc95df6e1d54e4ae1cab049e6e408, quickstart.md d7e0f19bf519c3949e5f0b071759b70b98b1e14d, contracts/plan-review-command.md c4cc7a135bd32c4e958fbbb4008e0c895bc6bdd3, test-plan.md ad8916928fb30ea73a76531fedc339943c878806, testing-review.md be7c231abcffef3c7cfd7e354a8af2ca99521d3c, plan-review.plan.md 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 1 · Fixed since the earlier review: 4
- Detail: /home/pfms/wfctl-specs/1065-skip-unchanged-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-015) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-011 fixed) |
| Testing adequacy | Outstanding (PR-005; PR-012, PR-013, PR-014 fixed) |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- **PR-005, MAJOR, open.** Carried from TR-005. `Escalations` E1 in `test-plan.md` still says the command reviews on a request in the arguments, while `Open clarifications` and O12 say the arguments start no review. Stands because the plan contract keeps an answered escalation entry as written, and the maintainer decides whether to edit it.
- **PR-015, MINOR, open.** `plan.md` says "three walkthroughs" in `Technical Context` and `Project Structure` and four in `Scale/Scope`. Stands because editing `plan.md` would make this review stale. It's filed as #1100.
- **PR-012, MINOR, fixed.** C17 is now in O9's `Cases` cell.
- **PR-013, MINOR, fixed.** C8 now changes the test plan above `## Assessment` and expects review.
- **PR-014, MINOR, fixed.** C15 now names the four ways a row doesn't match.
- **PR-016, MINOR, fixed.** `data-model.md` counts a report with no table, or no row to check, as changed.

# Plan review scan for #255

## Review 2026-12-06T19:27Z

- Verdict: unsatisfied
- Reviewed: plan.md c24d1ae6e74eddcf259a76fc2ab842b31cefff3d, spec.md f74211b2e6cbcdbdf5fd4939c5b719b42ed3449a, .specify/memory/constitution.md absent, design.md ec7f11ea1a15cc39e4fdef3acee42e6422776f03, docs/architecture/amended-record-needs-new-accept.md 4314717d9d94106d3782448360fe2f801838010c, research.md 87149c48b9cc21441af70b1b4cbf6ece7e97e4a3, data-model.md f26bcafbf75237568ffba9b203e7a1847133dc97, quickstart.md 4b43bb6c2978e79b5250a9d5aaaef5bf67051a13, contracts/guard-output.md b5b350d68b10f3f432aaac7dd2f4f59b2f6bc6cb, test-plan.md 57de879532aa32b2a3236c6824068aa084e12d3b, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/agent-accepts-own-records.md 09131260599bf83ff07b8bd7d64a0c6897d4d68c, docs/architecture/records-hold-testing-policy.md 6ba1d02ce4b0464ca34d6211769f565cc96872f7
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 3 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/255-records-amended-vs-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-002, PR-012) |
| Architecture and boundaries | Outstanding (PR-003, PR-004, PR-010) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-006, PR-007, PR-008, PR-009) |
| Security and reliability | Outstanding (PR-003, PR-005, PR-011) |

### Findings

- **PR-001, BLOCKER, open.** `data-model.md §Outcomes` lists a record as
  awaiting the user's accept when `amended` is followed by `implemented`, and
  `needs_reaccept` reads only the last `Log` line, so `wfctl arch accept`
  refuses it. Stands because the plan doesn't choose how the gate and the
  accept path agree.
- **PR-002, MAJOR, open.** `opening-a-change` § "When the guard refuses" has no
  entry for the new fix refusals and describes an unaccepted record only as
  proposed. Stands because the plan's change list leaves the skill out.
- **PR-003, MAJOR, open.** `threat-model.md` item 2 and `reviewing-security`
  step 2 say an accepted threat model can't be edited. Stands because the plan
  doesn't say whether an amendment may change one.
- **PR-004, MAJOR, open.** The plan rewrites `testing-strategy` and
  `software-design-decisions` without the wording, against the accepted
  `records-hold-testing-policy.md`. Stands because no artifact reconciles them.
- **PR-005, MINOR, open.** Added `Log` words come from raw lines, so a
  commented `accepted` line clears `awaiting`. Stands because `research.md §R4`
  doesn't use `_log_entries` for the words.
- **PR-006, MINOR, open.** "Decision text" collides with the exported
  `decision_text`. Stands because the artifacts use the same name.
- **PR-007, MINOR, open.** SC-004 traces to one synthetic record. Stands
  because no case runs over the real records.
- **PR-008, MINOR, open.** Existing assertions in `test_record_gate.py` and
  `test_pre_open.py` that the change breaks aren't listed. Stands because no
  case names them.
- **PR-009, MINOR, open.** No case covers the retired wording, the block order,
  or the guard side of SC-003. Stands because C7 and C14 don't reach them.
- **PR-010, MINOR, open.** The plan's git-call count is too low. Stands because
  the two checks share no state.
- **PR-011, MINOR, open.** Deleting an accepted record is in neither threat
  model list. Stands because the record doesn't name it.
- **PR-012, MINOR, open.** `design.md` prints a slug where the contract prints
  a path, and a proposed record with an `amended` line has no stated outcome.
  Stands because no artifact settles either.

## Review 2026-12-06T19:41Z

- Verdict: unsatisfied
- Reviewed: plan.md 44b9a1f6858078041b08ccb1ae64dbb0168cb8bc, spec.md 018d943fb7cb1b5dadad4cc853d8bb344f89f5f6, .specify/memory/constitution.md absent, design.md c5d9d7ef5ec4c868e190f49503c768c4ef3a5bbd, docs/architecture/amended-record-needs-new-accept.md 1c93fd6b4faf8198f73f72b9f0bcd24af8cde38f, docs/architecture/drawings/amended-record-needs-new-accept-state.svg 4f411f8d1ec7ea203568740d6f58e60f5fa5a2b2, research.md 5e6808cd72ce57bd5d07aff009f235be12289c37, data-model.md d32e0bc997dc8ee3ae1a32b7b416100d744543be, quickstart.md 4b43bb6c2978e79b5250a9d5aaaef5bf67051a13, contracts/guard-output.md 25c7b4595f8f54285bfd3344ace72234aac62016, test-plan.md c9121417888935e472e79e3c6a866b4264e99b42, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/agent-accepts-own-records.md 09131260599bf83ff07b8bd7d64a0c6897d4d68c, docs/architecture/records-hold-testing-policy.md 6ba1d02ce4b0464ca34d6211769f565cc96872f7, docs/architecture/branch-contexts-select-records.md 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c, docs/architecture/accept-supersedes-predecessor.md 0da9a3721ea6a9b812c1a9d10108d03c69d981dc, plan-review.plan.md c24d1ae6e74eddcf259a76fc2ab842b31cefff3d (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 0 · MINOR 4 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/255-records-amended-vs-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-013, PR-016) |
| Architecture and boundaries | Outstanding (PR-010, PR-015) |
| Adversarial implementation and verification | Outstanding (PR-014) |
| Security and reliability | Outstanding (PR-013) |

### Findings

- **PR-013, BLOCKER, open.** `spec.md` FR-013 says the threat model reference
  must stop requiring a successor for added codes, while FR-017 and research R7
  keep every threat model change on the supersede path. Stands because no
  wording satisfies both, and the fix belongs in the spec, the record, and the
  test plan.
- **PR-010, MINOR, open.** The plan's "at most about 15 extra git calls" is
  below the 24 - 27 its own breakdown gives for three records. Stands because
  `plan.md` and research R5 still carry the old figure.
- **PR-014, MINOR, open.** A hand-written `Log` entry wrapped onto continuation
  lines reads as an edit to the agreed text. Stands because research R3 leaves
  out only dated lines, and 31 accepted records carry wrapped entries.
- **PR-015, MINOR, open.** Three accepted records still give "an accepted
  record isn't edited" as a reason. Stands because the record's Consequences
  name only one of them.
- **PR-016, MINOR, open.** C14 says `SHIPPED` changes to five names, the test
  plan counts five skills, the Constitution Check counts one function, and the
  spec's validation list misses two test files. Stands because none was
  updated.
- **PR-001 to PR-009, PR-011, PR-012, fixed.** Fixed by FR-015 and research R6
  (one rule for the gate and the accept), FR-017 - FR-019 with R7 - R9 (the
  threat model, testing policies, level-3 records, and `opening-a-change`),
  FR-016 with R4 (comment-aware words), the agreed text name, C22 - C27, and
  the contract's last paragraph.

## Review 2026-12-06T19:48Z

- Verdict: satisfied
- Reviewed: plan.md 6f511dbbbcbad23d4cf405fdff496c226747243a, spec.md ddbc19e1263222e8196685d445754b59cc900d55, .specify/memory/constitution.md absent, design.md 1cf5ab66cc1d96a61d76fdece8699f1a7b0a135c, docs/architecture/amended-record-needs-new-accept.md 25919fbd17d0e8b28bf6cbe506aad6245be9b7fd, docs/architecture/drawings/amended-record-needs-new-accept-state.svg 4f411f8d1ec7ea203568740d6f58e60f5fa5a2b2, research.md ced2c3ea32888a711579aef0c18c76cca834f556, data-model.md a643da90aecbbb84b296de6a6ff0a4a2bff7c655, quickstart.md 4b43bb6c2978e79b5250a9d5aaaef5bf67051a13, contracts/guard-output.md 25c7b4595f8f54285bfd3344ace72234aac62016, test-plan.md 21e1484017d3d26b442448546e54f13d6d4cabc3, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/agent-accepts-own-records.md 09131260599bf83ff07b8bd7d64a0c6897d4d68c, docs/architecture/records-hold-testing-policy.md 6ba1d02ce4b0464ca34d6211769f565cc96872f7, docs/architecture/branch-contexts-select-records.md 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c, docs/architecture/accept-supersedes-predecessor.md 0da9a3721ea6a9b812c1a9d10108d03c69d981dc, plan-review.plan.md 44b9a1f6858078041b08ccb1ae64dbb0168cb8bc (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 5
- Detail: /home/pfms/wfctl-specs/255-records-amended-vs-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-013, PR-016 fixed) |
| Architecture and boundaries | Resolved (PR-010, PR-015 fixed) |
| Adversarial implementation and verification | Outstanding (PR-017) |
| Security and reliability | Resolved (PR-013 fixed) |

### Findings

- **PR-017, MINOR, open.** An indented line added under the trunk's last `Log`
  entry keeps the trunk lines a prefix and passes, while the same line under an
  earlier entry reads as `log-rewritten`. Stands because no artifact says which
  outcome is intended.
- **PR-013, BLOCKER, fixed.** Fixed by FR-013, US3 scenario 2, SC-005, R7, the
  record's Consequences, and C16, which now keep added codes on the supersede
  path with FR-017.
- **PR-014, MINOR, fixed.** Fixed by FR-016, R3, and C28, which read indented
  lines under a dated line as part of its entry.
- **PR-015, MINOR, fixed.** Fixed by the record's Consequences, which name the
  three records and the `governs` claim that no longer holds.
- **PR-010, MINOR, fixed.** Fixed by `plan.md` and R5, which give about 27
  calls for three records.
- **PR-016, MINOR, fixed.** Fixed by the corrected `SHIPPED`, skill count,
  Constitution Check, and validation list.

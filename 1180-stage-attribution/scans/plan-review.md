# Plan review scan for #1180

## Review 2026-12-14T13:47Z

- Verdict: unsatisfied
- Reviewed: plan.md bf40a8fb8216268be034ff2620a576c9da33f2d6, spec.md ba7f09bc4c854c49eabbdd1ce7a4803615a4ac48, .specify/memory/constitution.md absent, design.md f0429bff2c49d33e31c0b2573e7bf9fcec4775ff, docs/architecture/call-activity-from-evidence.md 9804e968870cc772b63787dd7c370586d125228c, docs/architecture/step-events-carry-task-counts.md 7e8d882254902e2c66af1a46ceb28df426544c06, docs/architecture/design/1180-activity-evidence-ladder.md ee7e1bb0eac916ffd4b8a45994f368502a96cc0e, research.md ce4b266e7f9c6d5a5de1bf1d6d9a4bf1835a2f8e, data-model.md cc8d1d44c9b9f4c5402f53ee8f7057f864dc63b4, quickstart.md a21044f0f691e58488baca51110f1f7dba6244c2, contracts/measurement-summary.md 95699c8abf7ece617de6e2fa1eb7846eeee9ab39, test-plan.md 0ef9e0295628d50641f95f06c8f84f828dad514c, testing-review.md 46351309e02d0caff40fefd18d7c19a0908705bc
- Review type: full (no plan copy from the earlier review)
- Open: BLOCKER 2 · MAJOR 12 · MINOR 11 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-002) |
| Requirements and traceability | Outstanding (PR-003, PR-007) |
| Architecture and boundaries | Outstanding (PR-004, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-005, PR-006, PR-008) |
| Testing adequacy | Outstanding (PR-010 to PR-025) |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- **PR-001, BLOCKER, open.** An event's record ID is a digest of its kept fields (`_sources.py` `event_records`), and `merge` never drops a stored record. Adding `session` and `seconds`, or trimming `step`, gives each re-read event a new ID. Stands because the plan has no migration, so verify runs and sign-offs count twice and old `end` records keep their command text.
- **PR-010, BLOCKER, open.** Carried from TR-001: the `attribution` block and `outcome.verify` `seconds` have no case. Stands because C9 and C10 don't assert them.
- **PR-002, MAJOR, open.** FR-019's summary half (`_agent_time`) and `_outcome`'s `seconds` aren't in the plan.
- **PR-003, MAJOR, open.** No rule reads the event `session` FR-013 keeps.
- **PR-011 to PR-020, MAJOR, open.** Carried from TR-002 to TR-011, as listed in the report.
- **PR-004 to PR-009, MINOR, open.** Where `_PLANNING_STEPS` lives, rule 10 for later positions, which records define a run window, the `VERIFY` regex's reach, rule 9's wording, and no fallback on #1159.
- **PR-021 to PR-025, MINOR, open.** Carried from TR-012 to TR-016.

## Review 2026-12-14T13:53Z

- Verdict: unsatisfied
- Reviewed: plan.md bf40a8fb8216268be034ff2620a576c9da33f2d6, spec.md ba7f09bc4c854c49eabbdd1ce7a4803615a4ac48, .specify/memory/constitution.md absent, design.md f0429bff2c49d33e31c0b2573e7bf9fcec4775ff, docs/architecture/call-activity-from-evidence.md 9804e968870cc772b63787dd7c370586d125228c, docs/architecture/step-events-carry-task-counts.md 7e8d882254902e2c66af1a46ceb28df426544c06, docs/architecture/design/1180-activity-evidence-ladder.md ee7e1bb0eac916ffd4b8a45994f368502a96cc0e, research.md ce4b266e7f9c6d5a5de1bf1d6d9a4bf1835a2f8e, data-model.md cc8d1d44c9b9f4c5402f53ee8f7057f864dc63b4, quickstart.md a21044f0f691e58488baca51110f1f7dba6244c2, contracts/measurement-summary.md 95699c8abf7ece617de6e2fa1eb7846eeee9ab39, test-plan.md b8e0635f41610c72fb437769e23c81ff68c35217, testing-review.md 6669b68ef95e3b082d9cf3e5c97fc81da01b6fd7, plan-review.plan.md bf40a8fb8216268be034ff2620a576c9da33f2d6 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 13 · MINOR 11 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-002) |
| Requirements and traceability | Outstanding (PR-003, PR-007) |
| Architecture and boundaries | Outstanding (PR-004, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-005, PR-006, PR-008) |
| Testing adequacy | Outstanding (PR-011 to PR-026; PR-010 fixed) |
| Security and reliability | Deferred (no trust boundary is touched) |

### Findings

- **PR-001, BLOCKER, open.** A new event field changes the event's record ID, so a re-collection keeps duplicates and the old `end` command text. Stands because plan.md is unchanged.
- **PR-010, BLOCKER, fixed.** Fixed by test-plan.md C9 and C10, which now assert the `attribution` block and `outcome.verify` `seconds`.
- **PR-026, MAJOR, open.** Carried from TR-017, new: C9 doesn't check `attribution`'s shares against the stage rows. It came from the TR-001 fix.
- **PR-002, PR-003, PR-011 to PR-020, MAJOR, open.** As in the earlier section.
- **PR-004 to PR-009, PR-021 to PR-025, MINOR, open.** As in the earlier section.

## Review 2026-12-14T14:27Z

- Verdict: unsatisfied
- Reviewed: plan.md 63aa936b7617bc0fca09683abb8a0ef765616baf, spec.md cb7e9ace938a3e79393707261f9113a8d408063a, .specify/memory/constitution.md absent, design.md 12e49d189eba6642120ec2e1c214574f40e24ea4, docs/architecture/call-activity-from-evidence.md ef46b0e3b2c4278fc907c24f171742667dc0f12d, docs/architecture/step-events-carry-task-counts.md 7e8d882254902e2c66af1a46ceb28df426544c06, docs/architecture/design/1180-activity-evidence-ladder.md ee7e1bb0eac916ffd4b8a45994f368502a96cc0e, research.md 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324, data-model.md 47720007f7074def5596539feea316a0ba6b3ac8, quickstart.md a21044f0f691e58488baca51110f1f7dba6244c2, contracts/measurement-summary.md 95699c8abf7ece617de6e2fa1eb7846eeee9ab39, test-plan.md ba9480db7fce409a524a19981ae6727861758f68, testing-review.md ca8078a093857f6c5ad5b8d713b3de722870922c, plan-review.plan.md bf40a8fb8216268be034ff2620a576c9da33f2d6 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 3 · MINOR 3 · Fixed since the earlier review: 25
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-027) |
| Requirements and traceability | Resolved (PR-002, PR-003, PR-005, PR-007 fixed) |
| Architecture and boundaries | Outstanding (PR-029; PR-004, PR-009 fixed) |
| Adversarial implementation and verification | Outstanding (PR-028; PR-001, PR-006, PR-008 fixed) |
| Testing adequacy | Outstanding (PR-030, PR-031, PR-032, PR-033; PR-010 to PR-026 fixed) |
| Security and reliability | Deferred (no trust boundary, authorization, or secret is touched) |

### Findings

- **PR-032, BLOCKER, open.** Carried from TR-029. For a step that is neither built in nor declared, plan.md gives its own position and `no-activity-evidence`, data-model.md gives `implementation`, and the contract has no position key for it.
- **PR-029, MAJOR, open.** No record lists the steps a repository declares, so the plan's declared and undeclared split can't be computed from the records alone.
- **PR-030, MAJOR, open.** Carried from TR-027. C29 pairs rules in the full order, missing rule 4 over rule 9 and rule 7 over rule 10.
- **PR-033, MAJOR, open.** Carried from TR-030. No obligation covers SC-001.
- **PR-027, MINOR, open.** data-model.md's `windows` still ends a never-completed run at any review start or step event.
- **PR-028, MINOR, open.** The concurrency sentence is one-sided and reads sequential spans as concurrent.
- **PR-031, MINOR, open.** Carried from TR-028. C22 leaves out `review-first-sign-off` and `review-agent-sign-off`.
- **PR-001 to PR-026, fixed.** Fixed by plan.md's record identity, evidence source, and measuring time sections, the amended spec and record, and the refined test plan.

## Review 2026-12-14T14:38Z

- Verdict: satisfied
- Reviewed: plan.md ed3d98a5b47adc41b02ad90c19e340ee322514e8, spec.md cb7e9ace938a3e79393707261f9113a8d408063a, .specify/memory/constitution.md absent, design.md 12e49d189eba6642120ec2e1c214574f40e24ea4, docs/architecture/call-activity-from-evidence.md ef46b0e3b2c4278fc907c24f171742667dc0f12d, docs/architecture/step-events-carry-task-counts.md 7e8d882254902e2c66af1a46ceb28df426544c06, docs/architecture/design/1180-activity-evidence-ladder.md ee7e1bb0eac916ffd4b8a45994f368502a96cc0e, research.md 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324, data-model.md 47720007f7074def5596539feea316a0ba6b3ac8, quickstart.md a21044f0f691e58488baca51110f1f7dba6244c2, contracts/measurement-summary.md 95699c8abf7ece617de6e2fa1eb7846eeee9ab39, test-plan.md 3ecda494790abb35be4f80b1b72c221b76164dd4, testing-review.md 91ba1c464cc4e77e389ca8111cad971c5f1b2188, plan-review.plan.md 63aa936b7617bc0fca09683abb8a0ef765616baf (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 4 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-027) |
| Architecture and boundaries | Resolved (PR-004, PR-029 fixed) |
| Adversarial implementation and verification | Resolved (PR-001, PR-005, PR-006, PR-008, PR-028 fixed) |
| Testing adequacy | Outstanding (PR-030, PR-031, PR-033, PR-034, PR-035) |
| Security and reliability | Deferred (no trust boundary, authorization, or secret is touched) |

### Findings

- **PR-032, BLOCKER, fixed.** Fixed by plan.md's bullet mapping a step that isn't built in to `implementation`, matching data-model.md and the contract.
- **PR-029, MAJOR, fixed.** Fixed by the same bullet, so the rules no longer need a list of declared steps.
- **PR-028, MINOR, fixed.** Fixed by the reworded concurrency bullet.
- **PR-030, MAJOR, open.** Carried from TR-027. C29 misses rule 4 over rule 9 and rule 7 over rule 10.
- **PR-033, MAJOR, open.** Carried from TR-030. No obligation covers SC-001.
- **PR-027, MINOR, open.** data-model.md's `windows` closers differ from the plan's.
- **PR-031, MINOR, open.** Carried from TR-028. Two sign-off closers have no case.
- **PR-034, MINOR, open.** Carried from TR-031. C26 and C11 say position `implement` where the value is `implementation`.
- **PR-035, MINOR, open.** Carried from TR-032. O25 keeps the one-sided concurrency wording.

## Review 2026-12-14T17:53Z

- Verdict: satisfied
- Reviewed: plan.md 862902f33dedb212af8a69b7cb0500397056aa04, spec.md 6fc272c1f86d1e2a9e37f45099d1a48efc291142, .specify/memory/constitution.md absent, design.md 12e49d189eba6642120ec2e1c214574f40e24ea4, docs/architecture/call-activity-from-evidence.md 91a65df95934bade133d551cbca473b7d0dc63a5, docs/architecture/step-events-carry-task-counts.md 7e8d882254902e2c66af1a46ceb28df426544c06, docs/architecture/design/1180-activity-evidence-ladder.md 7dd4b5b22e005eb33170306f887f735c05d84e52, research.md 85ee4e9f7d4ebc6b0c03ddd69e54f5492aae6324, data-model.md 045277c1f31273603fad7c3d12c04136b5a5026b, quickstart.md a21044f0f691e58488baca51110f1f7dba6244c2, contracts/measurement-summary.md 95699c8abf7ece617de6e2fa1eb7846eeee9ab39, test-plan.md 492e85efab86c9e77779aac861226770eea7da1c, testing-review.md 2cfc274afd687a69eaaf70406f5d23390103e782, plan-review.plan.md ed3d98a5b47adc41b02ad90c19e340ee322514e8 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 6 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/plan-review.md
- Reason: changed-input

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-042, PR-043; PR-027 fixed) |
| Requirements and traceability | Outstanding (PR-044) |
| Architecture and boundaries | Outstanding (PR-041) |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-036, PR-037, PR-038, PR-039, PR-040; PR-030, PR-031, PR-033, PR-034, PR-035 fixed) |
| Security and reliability | Deferred (no trust boundary, authorization, or secret is touched) |

### Findings

- **PR-036, MAJOR, open.** Carried from TR-033. C31 and C32 show only the next pass closing a pass window, so `review-start`, the three sign-offs, a step change, and a `start` for the pass's own step have no case.
- **PR-037, MAJOR, open.** Carried from TR-034. A plan pass with counts of zero and one with no counts aren't told apart, and the plan's rule 7 bullet names only the testing pass as having no counts.
- **PR-039, MAJOR, open.** Carried from TR-036. O38 and C34 leave out `waiting_time` staying its own figure and a subagent's first call taking no share.
- **PR-038, MINOR, open.** Carried from TR-035. C33 covers a testing pass at `implement` only.
- **PR-040, MINOR, open.** Carried from TR-037. No case has overlapping sessions inside a pass window, and the plan says nothing about FR-004 there.
- **PR-041, MINOR, open.** plan.md still names a `Context` in two places, which the ladder record's amendment and data-model.md both drop.
- **PR-042, MINOR, open.** data-model.md's `reason` list leaves out `pass-findings-not-recorded`, which FR-004b, the plan, and O36 name.
- **PR-043, MINOR, open.** The contract and FR-012 don't say where `agent_effort` sits or whether `measurement.md` shows it, while the issue says "the report".
- **PR-044, MINOR, open.** The issue counts a fix after a testing review finding as correction, the plan labels it `unattributed` since a testing pass records no counts, and the plan doesn't say the criterion is only partly met.
- **PR-027, PR-030, PR-031, PR-033, PR-034, PR-035, fixed.** Fixed by the data-model.md window closers and the test plan's C7, C17, C22, C26, C29, O14, and O25 edits.

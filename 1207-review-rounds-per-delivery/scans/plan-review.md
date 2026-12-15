# Plan review scan for #1207

## Review 2026-12-15T12:03Z

- Verdict: unsatisfied
- Reviewed: plan.md bc7aacee14c4e3a6401b9c6eedf2d88874b2b177, spec.md 1731692267847aeb580582a218fdacc0eea2ba65, design.md b7862d04610f6f27be1877c1719e723045673093, docs/architecture/design/1207-delivery-records-start-counts.md c0ce83633870d2660ed8b323d887b729250aaf0d, docs/architecture/design/1207-notes-number-authorizations.md 04ae77edca068a3110fb58e1c2be445c6ba81835, research.md 5d85f86330c9e1f03f14e26e0672c2bd354ac445, data-model.md 08b162b3d1e9daa501362fcbeb920c268b23ff7f, contracts/cli.md 172e20c38c2fc09d3b6f4b38e6fd6f3514e41a5f, contracts/review-notes.md d043221413e93868c492c53a852bde277056eb45, quickstart.md 4de73160a6de64c4c751d92ba502fcad7245a4c6, test-plan.md 24a34e8468cb26deb172618a4e8df07b9335a98b, testing-review.md 8eeb62ab1d86c20a607119240828f299eb0ea1f9, checklists/requirements.md efa04d0c2abe6d8f9c274e9446fc2efd7e505052, scans/clarify.md 0f1f818984daf4f4c428a746251c49ed35168e64, exceptions/worktree-guard/brainstorm.software-design.md e892fe60eb748d1bf76b72236c19480b8e0e1477, docs/architecture/review-rounds-per-delivery.md 9b523ee8b23f5d64a819357fec823e18d4731745, docs/architecture/review-round-window.md 467c830e281b97a95ac3269a7710961f964b97f1, docs/architecture/agent-signs-off-at-round-cap.md 225b04ad885d30b2899b4dc8dc51a191a11ea6c7, docs/architecture/first-review-group-sign-off.md c049e1c1a0f0289b446eacf0bd9ce1a7fa9441a5, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, AGENTS.md b5a8ee7fb7ada35ebf592307a83437f637c6d036, .specify/memory/constitution.md absent
- Review type: full (first review)
- Open: BLOCKER 4 · MAJOR 10 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1207-review-rounds-per-delivery/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-004, PR-013, PR-015, PR-019) |
| Architecture and boundaries | Outstanding (PR-003, PR-014, PR-016) |
| Adversarial implementation and verification | Outstanding (PR-013, PR-015, PR-017, PR-018, PR-020) |
| Testing adequacy | Outstanding (PR-001 - PR-012) |
| Security and reliability | Outstanding (PR-003, PR-014, PR-017, PR-021) |

### Findings

- **PR-001, BLOCKER, open.** (TR-001) The terminal confirmation has no obligation or case. Stands because: `contracts/cli.md` § Approval has the person type the delivery number, and no case tries a wrong answer.
- **PR-002, BLOCKER, open.** (TR-002) The measurement cases leave out the delivery, the added rounds, and the time. Stands because: `spec.md` § FR-025 requires four fields, and `test-plan.md` C33 checks one.
- **PR-003, BLOCKER, open.** (TR-003) A stacked branch's sign-off line can hide added rounds, and C41 doesn't try it. Stands because: `contracts/review-notes.md` § Reading, rule 2, names no issue, so it contradicts `research.md` § R-006.
- **PR-004, BLOCKER, open.** (TR-004) No source says whether a first group's own sign-off ends the added rounds. Stands because: `spec.md` § FR-009 names no kind of sign-off. The maintainer decides.
- **PR-005, MAJOR, open.** (TR-005) Nothing shows that an authorization doesn't allow a second agent sign-off. Stands because: `test-plan.md` C28 covers one agent sign-off, and `review-round-window.md` forbids a second.
- **PR-006, MAJOR, open.** (TR-006) Counting with WFCTL_STATE_DIR set, or with no issue in the branch name, has no case. Stands because: `spec.md` § Edge Cases states the behavior, and `test-plan.md` C17 covers only the authorize commands.
- **PR-007, MAJOR, open.** (TR-007) Two authorizations at once have no case. Stands because: `research.md` § R-003 takes the lock after the person confirms and names no second check.
- **PR-008, MAJOR, open.** (TR-008) C20 tries wrong types but not values that break the record's rules. Stands because: `data-model.md` § Delivery record states rules that `test-plan.md` C20 never breaks.
- **PR-009, MAJOR, open.** (TR-009) The crash risk the plan names has no obligation. Stands because: `plan.md` § Risks relies on a write order that no case checks.
- **PR-010, MAJOR, open.** (TR-010) The constraint that an older wfctl can read every changed file has no obligation. Stands because: `plan.md` § Constraints requires it, and `test-plan.md` C42 tests the opposite direction.
- **PR-011, MINOR, open.** (TR-011) The test C7 names checks only the exit code. Stands because: The test asserts only `exit_code == 1`.
- **PR-012, MINOR, open.** (TR-012) The completion criteria leave out checks the spec requires. Stands because: `spec.md` § Validation Strategy requires both.
- **PR-013, MAJOR, open.** Nothing says how a completed run finds the delivery its note names. Stands because: `run.json` names no delivery, and nothing links `round.json` to a run.
- **PR-014, MAJOR, open.** Opening a delivery hides an earlier blocker from the agent's sign-off. Stands because: `last_run_blocker` in `wfctl/_review.py` reads only the runs in the window the plan moves.
- **PR-015, MAJOR, open.** The fix named for a failed note write doesn't fix it. Stands because: `store_reviews_cmd` in `wfctl/cli.py` sends only notes that already exist.
- **PR-016, MAJOR, open.** The plan doesn't answer #1212's request about the shared functions. Stands because: The #1212 comment on issue #1207 has no reply, and `plan.md` § Risks covers only #1182. The maintainer decides.
- **PR-017, MINOR, open.** The locks don't cover a sign-off that overlaps an authorization. Stands because: `research.md` § R-003 names only `review start` and the authorize commands.
- **PR-018, MINOR, open.** "Equal to the limit" is stricter than the spec and today's recount. Stands because: `_recount` refuses only below the cap, and `contracts/review-notes.md` says "equal to the limit".
- **PR-019, MINOR, open.** FR-017 gives no exception for the first group. Stands because: `research.md` § R-008 makes an exception that `spec.md` § FR-017 lacks.
- **PR-020, MINOR, open.** An older wfctl is also a problem before delivery 2. Stands because: `spec.md` § Assumptions starts at delivery 2, and rounds added in delivery 1 cause the same trouble.
- **PR-021, MINOR, open.** R-005 doesn't say how the hook matches "authorize". Stands because: `wfctl/guard/_hook.py` matches some words as typed and others with quotes removed, and `research.md` § R-005 names neither.

## Review 2026-12-15T13:01Z

- Verdict: unsatisfied
- Reviewed: plan.md 25c0351970274fcb41ab1e28ff636e7b26505d5c, spec.md 983355aea37e113c7e0bb6179fb4da002a6edc88, design.md 8f6ba391adbe22787a146d6074927c5b32f3082c, docs/architecture/design/1207-delivery-records-start-counts.md c0ce83633870d2660ed8b323d887b729250aaf0d, docs/architecture/design/1207-note-lines-name-issue.md 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459, docs/architecture/design/1207-notes-number-authorizations.md 7eb7cb8856aa5fd56110ff281a46496e98f70fe5, research.md 47b6d76d718741fac11a6b7f5eedb844d62435c9, data-model.md 35d574c3701eda40c0ce9ffc5e499e132290bf3e, contracts/cli.md 14a9ad0e2df6e9fcfce61b5c2355743a022dc20a, contracts/review-notes.md 4c42d16f1a26441f905e861947e57befec41cfd1, quickstart.md 4de73160a6de64c4c751d92ba502fcad7245a4c6, test-plan.md 46fc1c0b526eebeae872f4c59c3e8ec882be1af3, testing-review.md ebe26fc45e28c8fb4400abd56574207761bcc8c8, checklists/requirements.md efa04d0c2abe6d8f9c274e9446fc2efd7e505052, scans/clarify.md 0f1f818984daf4f4c428a746251c49ed35168e64, exceptions/worktree-guard/brainstorm.software-design.md e892fe60eb748d1bf76b72236c19480b8e0e1477, docs/architecture/review-rounds-per-delivery.md 9b523ee8b23f5d64a819357fec823e18d4731745, docs/architecture/review-round-window.md 467c830e281b97a95ac3269a7710961f964b97f1, docs/architecture/agent-signs-off-at-round-cap.md 225b04ad885d30b2899b4dc8dc51a191a11ea6c7, docs/architecture/first-review-group-sign-off.md c049e1c1a0f0289b446eacf0bd9ce1a7fa9441a5, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, AGENTS.md b5a8ee7fb7ada35ebf592307a83437f637c6d036, .specify/memory/constitution.md absent, plan-review.plan.md bc7aacee14c4e3a6401b9c6eedf2d88874b2b177 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 7 · MINOR 4 · Fixed since the earlier review: 21
- Detail: /home/pfms/wfctl-specs/1207-review-rounds-per-delivery/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-022, PR-030) |
| Requirements and traceability | Outstanding (PR-030) |
| Architecture and boundaries | Outstanding (PR-022) |
| Adversarial implementation and verification | Outstanding (PR-030 - PR-033) |
| Testing adequacy | Outstanding (PR-022 - PR-029) |
| Security and reliability | Outstanding (PR-022, PR-031, PR-033) |

### Findings

- **PR-022, BLOCKER, open.** (TR-013) No case shows that the lower issue's rounds don't count on a stacked branch. Stands because: `contracts/review-notes.md` § Reading, rule 4, can be read as counting them, and `test-plan.md` C41 doesn't try it.
- **PR-023, MAJOR, open.** (TR-014) No case keeps old rounds out of delivery 2 in the recount. Stands because: `test-plan.md` C24 covers delivery 1 only.
- **PR-024, MAJOR, open.** (TR-015) A failed write during the agent's sign-off has no case. Stands because: `test-plan.md` C36 and C47 don't test `contracts/review-notes.md` § Writing, rule 4.
- **PR-025, MAJOR, open.** (TR-016) C60 doesn't check the number a sign-off writes to the notes. Stands because: `test-plan.md` C60 never recounts from the notes.
- **PR-026, MAJOR, open.** (TR-017) A sign-off count above the current count has no case once a delivery is open. Stands because: `data-model.md` § A group's standing states the rule, and `test-plan.md` C19 doesn't try it.
- **PR-027, MAJOR, open.** (TR-018) A person's sign-off with a missing or broken delivery record has no case. Stands because: `test-plan.md` O17 leaves the command out, and `data-model.md` § Sign-off doesn't say what number it records.
- **PR-028, MAJOR, open.** (TR-019) P10 covers only one of the three new files. Stands because: `data-model.md` § Round and § Run don't say how a malformed file is read.
- **PR-029, MAJOR, open.** (TR-020) The walkthrough is narrower than O27. Stands because: `test-plan.md` C34 follows one skill, and `plan.md` § Project Structure changes more.
- **PR-030, MINOR, open.** The new upgrade criterion has no requirement or obligation. Stands because: `spec.md` § FR-005 and `test-plan.md` O4 leave out the upgrade.
- **PR-031, MINOR, open.** An authorization on a commit the agent signed off makes GitHub stop counting that sign-off. Stands because: `contracts/review-notes.md` § Writing, rule 1, puts the line on HEAD, and `_counted` in `wfctl/_review_notes.py` reads it.
- **PR-032, MINOR, open.** A person's sign-off writes two note lines, with no order or repair. Stands because: `contracts/review-notes.md` § Writing has no rule for it.
- **PR-033, MINOR, open.** A refused delivery record has no stated way back. Stands because: `contracts/cli.md` and `data-model.md` name the file and no next step.
- **PR-001 to PR-021, fixed.** `plan-review.md` gives what fixed each one.

## Review 2026-12-15T13:41Z

- Verdict: satisfied
- Reviewed: plan.md 4ed2e6f3eef00b119a8621b769b208cb13b18513, spec.md 5e800465fce27f02dc98562f324d6f712d22dd71, design.md 0e312245b46e283081a3d7ff4a648d72f6baabaa, docs/architecture/design/1207-delivery-records-start-counts.md c0ce83633870d2660ed8b323d887b729250aaf0d, docs/architecture/design/1207-note-lines-name-issue.md 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459, docs/architecture/design/1207-earlier-names-from-reflog.md 47be418cd9922edb196cf4bb10e4603137e7bc58, research.md d56e0999315c4ae37880af913d33b765a4bd14aa, data-model.md c5fcd89a4f89c37eedad8cce5b359b26d2d33198, contracts/cli.md ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8, contracts/review-notes.md 7dcc2105156ee4de8f765c322e012c6c865bcd50, quickstart.md 4de73160a6de64c4c751d92ba502fcad7245a4c6, test-plan.md a435c51020e095d30cfdc0a9d2c2b902d43cba1f, testing-review.md 60a0bca94ba1670c6c735a04d42e936a89b5bad7, checklists/requirements.md efa04d0c2abe6d8f9c274e9446fc2efd7e505052, docs/architecture/delivery-rounds-follow-branch.md 891dd625a8d8e10846e70896c404903cfdc5c8bc, docs/architecture/review-rounds-per-delivery.md 16b76051063135cd8dcbc7ff72e6eca550947a19, docs/architecture/review-round-window.md 467c830e281b97a95ac3269a7710961f964b97f1, AGENTS.md b5a8ee7fb7ada35ebf592307a83437f637c6d036, .specify/memory/constitution.md absent, plan-review.plan.md 25c0351970274fcb41ab1e28ff636e7b26505d5c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 2 · Fixed since the earlier review: 12
- Detail: /home/pfms/wfctl-specs/1207-review-rounds-per-delivery/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-037, PR-038, PR-040) |
| Architecture and boundaries | Outstanding (PR-037, PR-040) |
| Adversarial implementation and verification | Outstanding (PR-039, PR-040) |
| Testing adequacy | Outstanding (PR-034 - PR-038) |
| Security and reliability | Outstanding (PR-034, PR-036, PR-039) |

### Findings

- **PR-034, MAJOR, open.** (TR-021) No case shows that opening a delivery leaves the agent's sign-off refused after a rename. Stands because: `test-plan.md` C71 and C73 don't tell the round count and the agent's check apart.
- **PR-035, MAJOR, open.** (TR-022) No case renames a branch that ran its rounds under a name with no issue. Stands because: `test-plan.md` C67 - C70 and C72 all start from a name with an issue.
- **PR-036, MAJOR, open.** (TR-023) C76 doesn't run the agent's sign-off when the reflog read fails. Stands because: `spec.md` § FR-029 relies on that read, and C76 runs only `review start` and status.
- **PR-037, MAJOR, open.** (TR-024) A renamed branch's ended rounds come back when another branch opens the next delivery. Stands because: `data-model.md` § A group's standing subtracts only what the open delivery recorded.
- **PR-038, MAJOR, open.** (TR-025) No case checks the cap message's count for this branch after a rename. Stands because: `research.md` § R-004 counts only rounds that name the current branch, and `spec.md` § FR-017 includes earlier names.
- **PR-039, MINOR, open.** A branch name with no ref looks like a failed reflog read. Stands because: `git reflog show` exits 128 there, and `data-model.md` doesn't say what happens.
- **PR-040, MINOR, open.** Opening a delivery also clears a second copy's earlier rounds. Stands because: `data-model.md` § Delivery record keys `earlier` by the old name only.
- **PR-022, BLOCKER, fixed.** Fixed by rule 4 in `contracts/review-notes.md` § Reading, and by the last stack in `test-plan.md` C41.
- **PR-023 to PR-033, fixed.** `plan-review.md` gives what fixed each one.

## Review 2026-12-15T15:03Z

- Verdict: satisfied
- Reviewed: plan.md 4ed2e6f3eef00b119a8621b769b208cb13b18513, spec.md d4c84422b88e35c93d092e89f4aed81dc860913b, design.md 0e312245b46e283081a3d7ff4a648d72f6baabaa, docs/architecture/design/1207-delivery-records-start-counts.md c0ce83633870d2660ed8b323d887b729250aaf0d, docs/architecture/design/1207-note-lines-name-issue.md 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459, docs/architecture/design/1207-earlier-names-from-reflog.md 47be418cd9922edb196cf4bb10e4603137e7bc58, research.md 5409aa139b0c40e4e5b1db034972ddba0af8b6f7, data-model.md d55051ec7e38ef17418903d5e3c9d9ae56e1670a, contracts/cli.md ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8, contracts/review-notes.md 7dcc2105156ee4de8f765c322e012c6c865bcd50, quickstart.md 4de73160a6de64c4c751d92ba502fcad7245a4c6, test-plan.md d4c141228519632e2d7d9e966a53f9e3f31d7328, testing-review.md e2fd679d93aa6bccd11d0b7c6c8598b3190e4e69, checklists/requirements.md efa04d0c2abe6d8f9c274e9446fc2efd7e505052, docs/architecture/delivery-rounds-follow-branch.md 891dd625a8d8e10846e70896c404903cfdc5c8bc, docs/architecture/review-rounds-per-delivery.md 16b76051063135cd8dcbc7ff72e6eca550947a19, docs/architecture/review-round-window.md 467c830e281b97a95ac3269a7710961f964b97f1, AGENTS.md b5a8ee7fb7ada35ebf592307a83437f637c6d036, .specify/memory/constitution.md absent, plan-review.plan.md 4ed2e6f3eef00b119a8621b769b208cb13b18513 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 3 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1207-review-rounds-per-delivery/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-041, PR-045, PR-046) |
| Requirements and traceability | Outstanding (PR-045) |
| Architecture and boundaries | Outstanding (PR-041) |
| Adversarial implementation and verification | Outstanding (PR-045, PR-046) |
| Testing adequacy | Outstanding (PR-041 - PR-044) |
| Security and reliability | Clear |

### Findings

- **PR-041, MAJOR, open.** (TR-026) No case renames a branch from one name with no issue to another. Stands because: `data-model.md` § A group's standing counts names "whose issue differs", and the approved design record counts "a different issue or none".
- **PR-042, MAJOR, open.** (TR-027) No case renames a branch again after it opened a delivery. Stands because: `test-plan.md` C71 never renames the branch a second time.
- **PR-043, MAJOR, open.** (TR-028) The copy case doesn't show that a delivery opened by the branch it was copied from doesn't count. Stands because: neither copy in C71 came from the other.
- **PR-044, MINOR, open.** (TR-029) C76 runs only one of the two authorize commands. Stands because: O62 names both.
- **PR-045, MINOR, open.** The cap message can count an earlier name's runs twice. Stands because: `research.md` R-004 adds the same runs by two routes after a rename between issues.
- **PR-046, MINOR, open.** The command contract has no message for a reflog git can't read. Stands because: `contracts/cli.md` has no row for it, and `data-model.md` gives each command a result.
- **PR-034 to PR-040, fixed.** `plan-review.md` gives what fixed each one.

# Plan review scan for #945

## Review 2026-12-03T00:56Z

- Verdict: satisfied
- Reviewed: plan.md 7fc15d1e0afe86bd55d72f722adbe367b7931508, spec.md 05c64134aa4408c47a719ee51280b447b696913f, .specify/memory/constitution.md absent, design.md 7e3797d24310a1f065ebc5e4ced8f10af3afb393, docs/architecture/design/945-first-group-rule-in-unreviewed.md a05f8dd61c4ac5d047c49123fcf644801e446911, docs/architecture/first-review-group-runs-once.md a175e51d7d07bd90dc9f2c7a134e842b5dce40dc, research.md c1112d58044d6c259cb3831e43c6c6fca0b6920a, data-model.md ee4ca36c81325312922188ae757e803b70641e1c, quickstart.md 3bbf9cc0221c0bc2a1b4fac883e1bf862be1b048, contracts/review-config.md 1c8a5fc83355ab9541440697196533fac1bf642d, scans/clarify.md 30d850054bc2d32fc2861d92a4a3760c5361d244, exceptions/consumer-repo/brainstorm.software-design.md 6b66fa615c65d40c9556044e42d852bb83d6e155
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 3 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /Users/andremarin/Development/wfctl-specs/945-final-review-group/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-002, PR-005, PR-006) |
| Architecture and boundaries | Outstanding (PR-003, PR-004, PR-007) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-008) |
| Security and reliability | Outstanding (PR-005, PR-006) |

### Findings

- **PR-001, MAJOR, open.** `review sign-off` checks notes for every group through
  `_review_notes.unlisted` (`cli.py` `review_sign_off_cmd`), so a fix commit after
  the first group's review comes back as one it owes. Stands because `plan.md`
  §Summary says sign-off needs no change.
- **PR-002, MAJOR, open.** `wfctl/agents/skills/opening-a-change/SKILL.md` Step 1
  still puts security and code first and runs every group every round, and SC-001
  has no test or quickstart step. Stands because `plan.md` §Source Code doesn't
  name the skill.
- **PR-003, MAJOR, open.** The plan doesn't say whether the one-first-group check
  runs on the branch's own `wfctl.json`. Stands because the shared `parse` would
  apply it there, and quickstart step 7 and US3 scenario 2 assume it doesn't.
- **PR-004, MINOR, open.** `docs/reference.md` line 306 and the `_review_config.py`
  docstring state the old order. Stands because neither is in `plan.md` §Source Code.
- **PR-005, MINOR, open.** FR-004 and R-001 say "the head or an ancestor of it",
  wider than the level-2 record's "a commit on the branch". Stands because a
  reviewed commit that reached the trunk satisfies the guard but not CI.
- **PR-006, MINOR, open.** Neither spec nor plan says whether `security` or `code`
  may be the first group. Stands because marking `code` first would stop it
  reviewing security's fixes.
- **PR-007, MINOR, open.** The accepted level-2 record doesn't mention that a
  sign-off releases the refusal. Stands because only the proposed level-3 record
  and the spec carry it.
- **PR-008, MINOR, open.** `start()` takes one `Group`, and the plan doesn't say
  how it learns which is first, or that the refusal comes before `_tally_round`.
  Stands because a refusal placed after the tally would spend a round.

## Review 2026-12-03T01:02Z

- Verdict: satisfied
- Reviewed: plan.md 73493722aaad78e2b3ed2366f6f56c66dd21244f, spec.md 05c64134aa4408c47a719ee51280b447b696913f, .specify/memory/constitution.md absent, design.md 7e3797d24310a1f065ebc5e4ced8f10af3afb393, docs/architecture/design/945-first-group-rule-in-unreviewed.md a05f8dd61c4ac5d047c49123fcf644801e446911, docs/architecture/first-review-group-runs-once.md a175e51d7d07bd90dc9f2c7a134e842b5dce40dc, research.md a6296dfd7cc8e6ed8d33dede5cf7525cddde479c, data-model.md 1b83d7087680769da2a11ac28745544d55a784aa, quickstart.md 78e09e7951df38d3404e493243ec6374d61342e5, contracts/review-config.md 1c8a5fc83355ab9541440697196533fac1bf642d, scans/clarify.md 30d850054bc2d32fc2861d92a4a3760c5361d244, exceptions/consumer-repo/brainstorm.software-design.md 6b66fa615c65d40c9556044e42d852bb83d6e155, plan-review.plan.md 7fc15d1e0afe86bd55d72f722adbe367b7931508 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 8 · Fixed since the earlier review: 3
- Detail: /Users/andremarin/Development/wfctl-specs/945-final-review-group/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-005, PR-006, PR-011) |
| Architecture and boundaries | Outstanding (PR-004, PR-007; PR-003 fixed) |
| Adversarial implementation and verification | Outstanding (PR-008, PR-010; PR-001 and PR-002 fixed) |
| Security and reliability | Outstanding (PR-005, PR-006, PR-009) |

### Findings

- **PR-001, MAJOR, fixed.** Fixed by research.md §R-007 and plan.md §Order of
  work step 5: sign-off skips `unlisted` for a first group the check left out.
- **PR-002, MAJOR, fixed.** Fixed by plan.md §Source Code and §Order of work
  step 7, which add `opening-a-change` Step 1, and quickstart step 8, which
  checks it.
- **PR-003, MAJOR, fixed.** Fixed by research.md §R-008 and data-model.md
  §Group: the check runs on every copy, and quickstart steps 9 and 10 agree.
- **PR-004, MINOR, open.** `docs/reference.md:306` and the `_review_config.py`
  docstring state the old order. Stands because the plan doesn't name them.
- **PR-005, MINOR, open.** "An ancestor of the head" is wider than "a branch
  commit". Stands because FR-004 and R-001 are unchanged.
- **PR-006, MINOR, open.** Nothing says whether `security` or `code` may be
  first. Stands because data-model.md and the contract are silent.
- **PR-007, MINOR, open.** The level-2 record doesn't mention the sign-off
  release. Stands because the record is unchanged.
- **PR-008, MINOR, open.** Where the refusal sits in `start()` is unstated.
  Stands because plan.md §Order of work step 6 doesn't say.
- **PR-009, MINOR, open.** The per-copy check can't see two first groups that
  only a merge brings together, since `required_at` checks each copy apart and
  the `review` job checks out the PR head. Stands because R-008's rationale
  claims the check prevents this.
- **PR-010, MINOR, open.** Quickstart step 7 can't be run by an agent in a
  scratch repo, and with nothing pending sign-off never prompts. Stands
  because the step is unchanged.
- **PR-011, MINOR, open.** R-008 points at quickstart step 7, now step 9, and
  US3 scenario 1 hits the same config error as scenario 2 when the trunk has a
  first group. Stands because the plan's test note names scenario 2 only.

## Review 2026-12-03T17:43Z

- Verdict: satisfied
- Reviewed: plan.md 6d3bfca0c9eb29eb221c24da90335e0cc923b5b3, spec.md 2cef43ff6a1bbaa091f24a2c5ff4946ebdbc0ad9, .specify/memory/constitution.md absent, design.md c463fa0e13b689406835f3519dfbcbffadf2fc07, docs/architecture/design/945-first-group-rule-in-unreviewed.md 5742d9320079244cb96306be0502e93b08682789, docs/architecture/first-review-group-sign-off.md 6f815ffd4580d35492b7c110b4a1aea7c0b425c3, docs/architecture/first-review-group-runs-once.md a175e51d7d07bd90dc9f2c7a134e842b5dce40dc, research.md da9f1ce617b968ef582d1124a9f180e01011c06f, data-model.md 084e8fdb72253aba00bfcb10664a8193633c90a3, quickstart.md 77b8751b97fa2c7bc19f9f4a6f30a2c0c85c0f84, contracts/review-config.md 49737da61909a4514241f6fef844af40d67196d1, scans/clarify.md 30d850054bc2d32fc2861d92a4a3760c5361d244, exceptions/consumer-repo/brainstorm.software-design.md 6b66fa615c65d40c9556044e42d852bb83d6e155, plan-review.plan.md 73493722aaad78e2b3ed2366f6f56c66dd21244f (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 5 · Fixed since the earlier review: 6
- Detail: /Users/andremarin/Development/wfctl-specs/945-final-review-group/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-006, PR-015; PR-005, PR-011 fixed) |
| Architecture and boundaries | Outstanding (PR-004; PR-007 fixed) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-013, PR-014; PR-008, PR-010 fixed) |
| Security and reliability | Outstanding (PR-006, PR-013, PR-014; PR-009 fixed) |

### Findings

- **PR-004, MINOR, open.** `docs/reference.md:306` and :404 and the
  `_review_config.py` docstring aren't in the plan. Stands because §Source Code
  doesn't list them.
- **PR-006, MAJOR, open.** Whether `security` or `code` may carry `"when":
  "first"` is unstated. Stands because with `--group`, a trunk marking
  `security` first makes `--group security` valid, which skips security alone,
  the option `first-review-group-sign-off.md` §Considered rejected.
- **PR-012, MINOR, open.** R-004 drops "a branch commit" from `review start`'s
  release. Stands because `start` reads the state directory, which can return a
  commit that reached the trunk.
- **PR-013, MINOR, open.** Whether `--group` keeps `--head` and the named-head
  check is unstated. Stands because the contract says only "as an ordinary
  sign-off does".
- **PR-014, MINOR, open.** What `--group` does when nothing is owed, including
  repairing a failed note write, is unstated. Stands because a failed note
  leaves the guard green and CI red.
- **PR-015, MINOR, open.** Nothing tells the agent the `--group` release
  exists. Stands because the refusal text and the skills name only `review
  start rabbit`.
- **PR-001, PR-002, PR-003, MAJOR, fixed** earlier; still hold.
- **PR-005, PR-007, PR-008, PR-009, PR-010, PR-011, MINOR, fixed** by the
  revision after the walkthrough.

## Review 2026-12-03T18:15Z

- Verdict: satisfied
- Reviewed: plan.md 06f5e170d8a3178668eec71ddc99f720a5911809, spec.md f32b004c044e3afd517ffc38e448988e2ea22027, .specify/memory/constitution.md absent, design.md d3eb3a4b00a95bc5dbe7d9f4b0bcbcd03d26780a, docs/architecture/design/945-first-group-rule-in-unreviewed.md 86456fea88c5752beb8b15adfb59237cc6782817, docs/architecture/first-review-group-sign-off.md 77ec3062857ce67904699dda6928d58b37f6a029, docs/architecture/first-review-group-runs-once.md a175e51d7d07bd90dc9f2c7a134e842b5dce40dc, research.md 9a242237cd23ec5f1dc92414daa7103cc2dfc923, data-model.md cbf7c7d1416afc42ba3775ade806d32dbe21754f, quickstart.md e7d0ea975d9ac512ad6706667d7483c4d11db950, contracts/review-config.md 936027370b30eef726e8ad04ac979b8456bdb01c, scans/clarify.md 30d850054bc2d32fc2861d92a4a3760c5361d244, exceptions/consumer-repo/brainstorm.software-design.md 6b66fa615c65d40c9556044e42d852bb83d6e155, plan-review.plan.md 6d3bfca0c9eb29eb221c24da90335e0cc923b5b3 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 6
- Detail: /Users/andremarin/Development/wfctl-specs/945-final-review-group/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-016; PR-006, PR-015 fixed) |
| Architecture and boundaries | Resolved (PR-004 fixed) |
| Adversarial implementation and verification | Resolved (PR-012, PR-013, PR-014 fixed) |
| Security and reliability | Resolved (PR-006, PR-013, PR-014 fixed) |

### Findings

- **PR-016, MINOR, open.** `docs/reference.md:341-343`, `AGENTS.md:402`, and
  `opening-a-change/SKILL.md:94-95` say every sign-off gives each group more
  rounds. Stands because the `--group` sign-off opens no round window, and the
  plan edits those files without naming these sentences.
- **PR-004, MINOR, fixed.** `plan.md §Source Code` now lists
  `docs/reference.md` and the `_review_config.py` docstring.
- **PR-006, MAJOR, fixed.** `when` on `security` or `code` is a `check config`
  finding in every copy (FR-002, data-model Validation 3, the contract, and the
  record's ninth "Must keep catching" form).
- **PR-012, MINOR, fixed.** R-004 and step 7 have `start` refuse while
  `unreviewed` lists the first group, with a test for a reviewed commit on the
  trunk.
- **PR-013, MINOR, fixed.** `--group` goes through `named_head_refusal`.
- **PR-014, MINOR, fixed.** `--group` with nothing owed writes nothing, except
  the note repair when `first-sign-off.json` is at the head.
- **PR-015, MINOR, fixed.** The refusal, both skills, and `AGENTS.md` name the
  `--group` sign-off.

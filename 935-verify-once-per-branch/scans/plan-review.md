# Plan review scan for #935

## Review 2026-12-02T05:05Z

- Verdict: satisfied
- Reviewed: plan.md c177f4a08c865f14d7a0e26478d3b2ffccbf75d5, spec.md 72d56b626481ce3b70a72f31f92ad7cd2d3f4efb, .specify/memory/constitution.md absent, design.md 59d0bba990532ac2d0d9aa53df463aa16ed6b26b, docs/architecture/design/935-verify-kinds-in-separate-records.md b17ccb80552336088a94ceca44e768776b7536d9, docs/architecture/design/935-light-list-matches-test-names.md ed6633d183af38a368231f9da676858eaef35ead, docs/architecture/light-verify-between-review-rounds.md 04dd2f6a76ef176d47d40c13114998e796062227, docs/architecture/open-pr-ends-local-full-verify.md c4e65f10d45aef2b5eb05d7fb1136bd21d8a20bd, docs/architecture/review-step-reads-guard-state.md 94ab0f6dbcfea44ae996a29e81922802fa25efec, docs/architecture/readiness-is-not-a-step-state.md 13b04260a9091492fd9444c4bf86284cd33c8026, research.md 647ae0679dcf67facaa3f568e88ddbd747ec4da9, data-model.md e1083c6fe2c1531664fb5ddd30b5237aa1e2cdfd, contracts/cli.md 5a9f7230c6427fd3573dbbe0b7db1ecfa722b0b4, quickstart.md 4c1574acec69f1c9104ba8e5d2a2943b62c55763
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 3 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /workspaces/wfctl-specs/935-verify-once-per-branch/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-002, PR-004, PR-005, PR-011) |
| Architecture and boundaries | Outstanding (PR-001, PR-003, PR-010) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-007, PR-009) |
| Security and reliability | Outstanding (PR-008) |

### Findings

- **PR-001, MAJOR, open.** `research.md §R4` puts the `full-verify` text in
  `reason`, and the roll-up in `_pipeline.py` would then route review to
  `/fanning-out-code-review` with `auto: false`. Stands because the plan never
  says the text goes in `display`.
- **PR-002, MAJOR, open.** `research.md §R2`, `§R7`, and `data-model.md` give
  three different reasons for "no pass at HEAD" with a light list in use.
  Stands because no single ordered rule is written.
- **PR-003, MAJOR, open.** `research.md §R7` makes the definition of done fact
  read the substep's state, which the `facts()` docstring and
  `readiness-is-not-a-step-state` (proposed) say no fact does. Stands because
  the plan doesn't name the crossing or its reason.
- **PR-004, MINOR, open.** The status example shows `review ●` where the
  roll-up prints `review ▶`.
- **PR-005, MINOR, open.** `research.md §R4` case 2 changes FR-007 without
  amending the spec, and `check-body` has no rule for that case.
- **PR-006, MINOR, open.** The notice is false in a repository with no `verify`
  list or a malformed `verify_light`.
- **PR-007, MINOR, open.** `research.md §R5` doesn't say when `check-body` asks
  the tracker, since it reads no review state.
- **PR-008, MINOR, open.** Any output from the tracker's `branch` verb reads as
  an open PR, and each status in that window can wait 15 seconds.
- **PR-009, MINOR, open.** The test map names `tests/test_check_body*.py`, which
  doesn't exist, and leaves out `tests/test_pipeline_needs_person.py`.
- **PR-010, MINOR, open.** The design records and `design.md` still describe
  `--light` writing only the light file and `wfctl verify` as the next command.
- **PR-011, MINOR, open.** FR-017 names the `speckit-implement` skill, and the
  plan edits its wrapper instead.

## Review 2026-12-02T05:15Z

- Verdict: satisfied
- Reviewed: plan.md 696d5042d281020f4bae829d683c9c0f854a8bae, spec.md e52d2af700de52cdf4dd5eb91362cb42e7e7420d, .specify/memory/constitution.md absent, design.md 8568f053bc986a312c282df1362e0e282ebb6531, docs/architecture/design/935-verify-kinds-in-separate-records.md 9d2d3ed12b003c222e9999f0ee78bf738952c222, docs/architecture/design/935-light-list-matches-test-names.md ed6633d183af38a368231f9da676858eaef35ead, docs/architecture/light-verify-between-review-rounds.md 27c14fa159d326e03e76c68d93337e7ecbb9860c, docs/architecture/open-pr-ends-local-full-verify.md c4e65f10d45aef2b5eb05d7fb1136bd21d8a20bd, docs/architecture/review-step-reads-guard-state.md 94ab0f6dbcfea44ae996a29e81922802fa25efec, docs/architecture/readiness-is-not-a-step-state.md 13b04260a9091492fd9444c4bf86284cd33c8026, research.md 83bbc3897fe5f703d6739f7f9730df4d628200fc, data-model.md 08d7f2013c2927939b3a4c570aeab466f5d2c872, contracts/cli.md 302980ddbbd6a9bf16eb2039a4db0fdffb13329f, quickstart.md 4c1574acec69f1c9104ba8e5d2a2943b62c55763, plan-review.plan.md c177f4a08c865f14d7a0e26478d3b2ffccbf75d5 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 6 · Fixed since the earlier review: 11
- Detail: /workspaces/wfctl-specs/935-verify-once-per-branch/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-013) |
| Architecture and boundaries | Resolved (PR-001, PR-003, PR-010 fixed) |
| Adversarial implementation and verification | Outstanding (PR-014, PR-015, PR-017) |
| Security and reliability | Outstanding (PR-016) |

### Findings

- **PR-001 to PR-011, fixed.** Fixed by `research.md` R2, R4, R5, R7, R9, R12,
  and R14 - R16, the data model's substep and `verification_block` tables, the
  contract's status and `check-body` sections, FR-007, FR-009, FR-013, FR-014,
  and FR-017, the plan's test map and Constitution Check, and the amended
  design records and `design.md`.
- **PR-012, MINOR, open.** FR-009, Story 3 scenario 1, and the open-PR record's
  Decision leave out FR-007's failed-full-run exception, and FR-007 says
  "failed" where R4 says "failed or inconclusive".
- **PR-013, MINOR, open.** The verify-kinds record and a spec edge case still
  say the PR gate reads only `verify.json` and `check-body` needs no change.
  R1's definition-of-done sentence and `design.md` MVP Scope item 6 are out of
  date.
- **PR-014, MINOR, open.** R14 ties the light-run stop to auto-approve, but a
  held step routes with `auto: false` whatever the grant.
- **PR-015, MINOR, open.** R2's light-list order doesn't place the malformed or
  missing `verify` checks, `light_declared` ignores `verify`, and an
  inconclusive full record names `wfctl verify` while `next:` names `--light`.
- **PR-016, MINOR, open.** The tracker is asked when a failed full record at
  HEAD makes its answer irrelevant, and R5's "failed or not" disagrees with the
  contract's `check-body` order.
- **PR-017, MINOR, open.** The status example shows `/full-verify` on the
  substep row where a pass with text prints its text.

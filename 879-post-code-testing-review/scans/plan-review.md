# Plan review scan for #879

## Review 2026-12-06T19:11Z

- Verdict: satisfied
- Reviewed: plan.md fd717a61347f2f41600e0a7d422a706c7d4a2acd, spec.md 2a8e44d6c50edb02e7da6d197c033c00b88849dc, .specify/memory/constitution.md absent, design.md b16eabc8e61a30a8bec135bb682e0a00122f057f, docs/architecture/design/879-testing-report-shape.md e9d42db11a17c85ac1b5f25283d6020483797b22, docs/architecture/design/879-testing-findings-reconciliation.md 3cf9d87db58fc07f39fe9c76289cae78d5576309, docs/architecture/post-code-testing-review-group.md 230ec417903da39f99631a9a7641a701a9c9223a, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md afffd209a9250312e8e7e835e60874e5152f9fca, data-model.md b22de9713414e6065c3f64b921fd077b228627e3, quickstart.md 41b014569995368627f75c355cf3060e53faaa8c, contracts/testing-report.md dae1cdcabca6b11d7c4b2ebf81c6583fb09e8f88, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md ecee87038d5d9775b42cf86f2694169a7dd0ec38, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/test-planning/references/plan-contract.md cb813b42d2fa42dff53f7debaaf26090db91d8aa, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7f8d2ad7ad09777e6196ae264bbab29a271ef0a6, wfctl/agents/skills/fanning-out-code-review/SKILL.md 44bd62a95cbce1e55a072af59161fdef8959b33a, wfctl/agents/skills/opening-a-change/SKILL.md 14910ae3bba74931461aef8d8ca87eb15fbe0be1, docs/reference.md e3b37f44bb6846c19fbd98e727f13d617a4b97fd, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 8 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-011, PR-013) |
| Requirements and traceability | Outstanding (PR-006, PR-007, PR-009, PR-012) |
| Architecture and boundaries | Outstanding (PR-001, PR-005) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-003, PR-004, PR-008, PR-010) |
| Security and reliability | Clear |

### Findings

- **PR-001, MAJOR, open.** `plan-contract.md` and `implementing-the-plan.md`
  tell the post-code reviewer to check out a commit's parent and rerun the
  test, and `implementation-evidence-in-test-plan.md` says the reviewer
  "reruns the failing commit". Stands because FR-009 forbids it and the plan
  edits neither reference.
- **PR-002, MAJOR, open.** No status is given for an obligation whose
  failing-commit claim was "not replayed", and the data model and contract
  example disagree. Stands because no artifact settles it.
- **PR-003, MAJOR, open.** The `definition of done` fact can read `met` on a
  light pass, and reads `unmet` after a fix commit. Stands because research R2
  treats it as "the suite passes at HEAD" and says nothing about `unmet`.
- **PR-004, MAJOR, open.** `wfctl issue view` prints no comment text, so
  research R8 can't confirm an acceptance written in a comment.
- **PR-005, MAJOR, open.** `escalated` isn't a panel disposition, the
  implementing agent may not edit `Obligations` or `Escalations`, and
  `opening-a-change` keeps panel output out of the PR body. Stands because
  the spec and data model rely on all three.
- **PR-006, MAJOR, open.** The rubric's content isn't outlined, and changed,
  removed or skipped tests, regression protection, and residual risk trace to
  no requirement.
- **PR-007, MAJOR, open.** No obligation covers FR-002, FR-003, FR-011's
  no-threshold clause, or R8, and C4 doesn't check the dimension sections.
- **PR-008, MAJOR, open.** C10 can't show O21, O12's withdrawn row, or O16 as
  seeded.
- **PR-009, MINOR, open.** O17 is escalated though FR-012 states its outcome.
- **PR-010, MINOR, open.** `withdrawn` is a fifth status in the contract and
  data model, while the spec has four.
- **PR-011, MINOR, open.** Research R5's nesting doesn't parse, C7 doesn't say
  how it finds the block, and C3 passes with no examples.
- **PR-012, MINOR, open.** The docs scope narrows design.md's "any other page"
  without saying why, and AGENTS.md also documents groups.
- **PR-013, MINOR, open.** `wfctl doctor` is missing from the validation plan.

## Review 2026-12-06T19:23Z

- Verdict: satisfied
- Reviewed: plan.md 6b094531dce177d21544a9ace78adc37e75523c7, spec.md f1ceb0abbea6bb7473300c440e17ceaf9c5e26db, .specify/memory/constitution.md absent, design.md b16eabc8e61a30a8bec135bb682e0a00122f057f, docs/architecture/design/879-testing-report-shape.md e9d42db11a17c85ac1b5f25283d6020483797b22, docs/architecture/design/879-testing-findings-reconciliation.md 3cf9d87db58fc07f39fe9c76289cae78d5576309, docs/architecture/post-code-testing-review-group.md 230ec417903da39f99631a9a7641a701a9c9223a, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 2f74f2b920edf776e6d24f1c12ca4287169ef381, data-model.md d2298c9ec00cd713bdca560e80ab0037fbfcecd8, quickstart.md baa491aad62b9df1771600be8f71bd26053355bc, contracts/testing-report.md 016e526e0a7f9607ee3273214c94b33ff6f34ca5, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md fa479b63f82f33e69be338556589cce984765fa4, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/test-planning/references/plan-contract.md cb813b42d2fa42dff53f7debaaf26090db91d8aa, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7f8d2ad7ad09777e6196ae264bbab29a271ef0a6, wfctl/agents/skills/test-planning/SKILL.md 8fa75c89b6af5afe9f870c3745dc42fa6d7e7a9b, wfctl/agents/skills/fanning-out-code-review/SKILL.md 44bd62a95cbce1e55a072af59161fdef8959b33a, wfctl/agents/skills/opening-a-change/SKILL.md 14910ae3bba74931461aef8d8ca87eb15fbe0be1, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md e3b37f44bb6846c19fbd98e727f13d617a4b97fd, AGENTS.md b6f4008d8ac6d647432098194936882c5937c181, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md fd717a61347f2f41600e0a7d422a706c7d4a2acd (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 6 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-017, PR-019) |
| Requirements and traceability | Outstanding (PR-020, PR-021) |
| Architecture and boundaries | Outstanding (PR-014, PR-018) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-016) |
| Security and reliability | Outstanding (PR-015) |

### Findings

- **PR-014, MAJOR, open.** FR-013 has the coordinator escalate by running
  `/test-planning` with the finding, and `test-planning/SKILL.md` names no
  trigger for a review finding. Stands because the plan doesn't edit that
  skill.
- **PR-015, MAJOR, open.** A withdrawal or a narrowed expected outcome made
  after the testing run reaches no person, since FR-020 puts only `escalated`
  obligations in the PR body. Stands because the P5 premise doesn't hold.
- **PR-016, MAJOR, open.** FR-005's `failed before` rule leaves out the form
  #872 added for a case written after its code, whose commit holds only the
  code. Stands because those rows would read unresolved with no fix.
- **PR-017, MINOR, open.** `fact_definition_of_done` has five forms and
  research R2 names three.
- **PR-018, MINOR, open.** The two proposed design records still say three
  dispositions and give `withdrawn` a status.
- **PR-019, MINOR, open.** The phases, task order, Validation Strategy, and
  C10 step 8 describe the earlier scope.
- **PR-020, MINOR, open.** FR-004's clause for a withdrawal that doesn't hold
  has no obligation, and C16 shows half of O31.
- **PR-021, MINOR, open.** FR-020 names Test Details, which only wfctl's own
  PR template has.
- **PR-001 to PR-013, fixed.** Fixed by FR-005, FR-009, FR-013, FR-019 to
  FR-021, research R2, R5, R8, R10, R11, the data model, the report contract,
  the plan's file list, and test-plan obligations O26 to O34 with cases C14 to
  C18.

## Review 2026-12-06T19:33Z

- Verdict: satisfied
- Reviewed: plan.md 7a4329c56c7f02baa038257406e8591ff56ae97d, spec.md be459cbc10f1c2757bef161f2f1e878264bd941d, .specify/memory/constitution.md absent, design.md b16eabc8e61a30a8bec135bb682e0a00122f057f, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md 230ec417903da39f99631a9a7641a701a9c9223a, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md fa7517b1ef4d7781a178e87be5a7c62c40dd7881, data-model.md caf30fb00ccdeef2ac14c9534c11aaa1f6d69720, quickstart.md 54dc07fc0f4a109baec3b2426b4eaa6b8d0687cf, contracts/testing-report.md 527c2b1f61240b41e159f547e07495cf549f5787, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md 801c6c1b01321b62db9de6fbac1e915f9181d6e1, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/test-planning/references/plan-contract.md cb813b42d2fa42dff53f7debaaf26090db91d8aa, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7f8d2ad7ad09777e6196ae264bbab29a271ef0a6, wfctl/agents/skills/test-planning/SKILL.md 8fa75c89b6af5afe9f870c3745dc42fa6d7e7a9b, wfctl/agents/skills/fanning-out-code-review/SKILL.md 44bd62a95cbce1e55a072af59161fdef8959b33a, wfctl/agents/skills/opening-a-change/SKILL.md 14910ae3bba74931461aef8d8ca87eb15fbe0be1, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md e3b37f44bb6846c19fbd98e727f13d617a4b97fd, AGENTS.md b6f4008d8ac6d647432098194936882c5937c181, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md 6b094531dce177d21544a9ace78adc37e75523c7 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 4 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-017, PR-019 fixed) |
| Requirements and traceability | Outstanding (PR-024) |
| Architecture and boundaries | Outstanding (PR-022, PR-025) |
| Adversarial implementation and verification | Outstanding (PR-023) |
| Security and reliability | Resolved (PR-015 fixed) |

### Findings

- **PR-022, MINOR, open.** `post-code-testing-review-group.md` §Considered
  and `design.md` still say every plan edit after a review reaches a person,
  while the spec, research R11, and test-plan P5 now say a rewritten expected
  outcome doesn't until #873.
- **PR-023, MINOR, open.** The walkthrough checks that the escalation run left
  the other obligations alone, and not that it left the escalated one's
  expected outcome alone.
- **PR-024, MINOR, open.** No obligation states FR-015's three seeded defects
  in the examples.
- **PR-025, MINOR, open.** Nothing says how a later testing run reports an
  obligation the plan already marks `escalated`, so the coordinator could
  spend rounds on a finding only a person can close.
- **PR-014 to PR-021, fixed.** Fixed by FR-005's three forms, FR-013's limit
  on the escalation run and the fifth `test-planning` trigger, FR-020's
  withdrawn rule and fallback section, research R2's five forms, the revised
  design records in 03ecdd04, the plan's order and phases, and O35 to O37 with
  C19.

## Review 2026-12-08T16:21Z

- Verdict: satisfied
- Reviewed: plan.md a2ff4df82f125637e6a9ea069f10386f057fcd5c, spec.md 367a0c9125630e10cfd0c9b9a4f747466f14054c, .specify/memory/constitution.md absent, design.md 50c0d477001513e85a715cfff0a0b84ad8a5768e, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md f18b1d1053459b804ad42e3fd0300cd5ba156298, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md dcec563c5f68664e2b0c971488a114a9247e34e9, data-model.md c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b, quickstart.md 102576a956a0756ba2a5c0096df7f07d3807471f, contracts/testing-report.md 354db8e5185cc921c02f539bdc0477dd5c2c1a4e, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md 6b3896d85117585dccba35009bc489816cc1505d, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/test-planning/references/plan-contract.md cb813b42d2fa42dff53f7debaaf26090db91d8aa, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7f8d2ad7ad09777e6196ae264bbab29a271ef0a6, wfctl/agents/skills/test-planning/SKILL.md 8fa75c89b6af5afe9f870c3745dc42fa6d7e7a9b, wfctl/agents/skills/fanning-out-code-review/SKILL.md 44bd62a95cbce1e55a072af59161fdef8959b33a, wfctl/agents/skills/opening-a-change/SKILL.md 14910ae3bba74931461aef8d8ca87eb15fbe0be1, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md adfcd60dc0108fabd1ad764723f32518f114d454, AGENTS.md 260d19adf07ad1dcc44d88a26f23415f114cd9cc, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md 7a4329c56c7f02baa038257406e8591ff56ae97d (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 4 · Fixed since the earlier review: 4
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-028) |
| Requirements and traceability | Outstanding (PR-029) |
| Architecture and boundaries | Outstanding (PR-032; PR-022 fixed) |
| Adversarial implementation and verification | Outstanding (PR-027, PR-030, PR-031; PR-023 to PR-025 fixed) |
| Security and reliability | Outstanding (PR-026) |

### Findings

- **PR-026, MAJOR, open.** FR-025, US3 scenario 5, O44, C23, and C25 record
  the sign-off stop with `wfctl report-block`, which records a host refusal
  and is released only by `report-action`. PR #1030 removed that use from its
  own testing stop, and `plan.md` says only "asks the user".
- **PR-027, MAJOR, open.** FR-022 and contract rule 15 don't say which open
  pre-code findings make an obligation unresolved, so an open MINOR, or a
  finding about a case or a family, would read as a `BLOCKER`.
- **PR-028, MAJOR, open.** Contract rule 14 points `Decides` at #878's form,
  a bullet under a `### TR-NNN` heading, which doesn't fit the one-line
  post-code finding.
- **PR-029, MINOR, open.** `§Phases` still says R1 to R11, `§Dependency and
  order` step 2 leaves out C24 and C25, and the rubric's stop paragraph
  leaves out the `Decides` trigger.
- **PR-030, MINOR, open.** FR-023 reports an `Assessment` reading `Reviewed:
  plan.md <id>` as stale, though #878 treats it as not yet assessed.
- **PR-031, MINOR, open.** C20 never leaves `Assessment` pending, and C21
  doesn't check that the reviewer then checks the added obligation.
- **PR-032, MINOR, open.** Commit b121730d edited the accepted record
  `post-code-testing-review-group.md` with no `amended` line in its Log.
- **PR-022 to PR-025, MINOR, fixed.** Fixed by the record and `design.md`
  naming #873, O36 and C10 step 7, O38 and C4, and FR-013 with O39 and C10
  step 8.

## Review 2026-12-08T16:31Z

- Verdict: satisfied
- Reviewed: plan.md 58ec62848dd68116e8cabf4c43a7511fd473e7b8, spec.md 3cb505af983a3621d9b966fb361d1dbc4156ac27, .specify/memory/constitution.md absent, design.md 50c0d477001513e85a715cfff0a0b84ad8a5768e, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md 0063da801013d120ecd2d3286ada05463d44cbee, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 5cf0060b2c2fbc4871d8d869cd01bbea535eab43, data-model.md c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b, quickstart.md aed386531556e37b9d02c2033688c9a7ccd50192, contracts/testing-report.md 02543a8f302d27897eb0c2ff8598654bd82722b6, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md 34fd04dd6baf4eda44306e5d13a552a4720d81b1, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/test-planning/references/plan-contract.md cb813b42d2fa42dff53f7debaaf26090db91d8aa, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7f8d2ad7ad09777e6196ae264bbab29a271ef0a6, wfctl/agents/skills/test-planning/SKILL.md 8fa75c89b6af5afe9f870c3745dc42fa6d7e7a9b, wfctl/agents/skills/fanning-out-code-review/SKILL.md 44bd62a95cbce1e55a072af59161fdef8959b33a, wfctl/agents/skills/opening-a-change/SKILL.md 14910ae3bba74931461aef8d8ca87eb15fbe0be1, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md adfcd60dc0108fabd1ad764723f32518f114d454, AGENTS.md 260d19adf07ad1dcc44d88a26f23415f114cd9cc, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md a2ff4df82f125637e6a9ea069f10386f057fcd5c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-028 fixed) |
| Requirements and traceability | Outstanding (PR-033; PR-029 fixed) |
| Architecture and boundaries | Resolved (PR-032 fixed) |
| Adversarial implementation and verification | Outstanding (PR-034; PR-027, PR-030, PR-031 fixed) |
| Security and reliability | Resolved (PR-026 fixed) |

### Findings

- **PR-033, MINOR, open.** US1 scenario 5 and research R10's 2026-12-08
  addendum still say any open pre-code finding keeps its obligation
  unresolved, and R10 states FR-023 without the planned-part form.
- **PR-034, MINOR, open.** FR-022's third trigger, an `Assessment` carrying
  only `Reviewed: plan.md <id>`, has no obligation or walkthrough step.
- **PR-026 to PR-032, fixed.** Fixed by FR-025 following #1030's sign-off
  stop, FR-022's priority limit and contract rule 15, contract rule 14's
  `Decides` suffix, the plan's phases and order, FR-022 and FR-023's
  `Reviewed` forms, C20 and C21's new steps, and the `amended` Log line in
  d04fb490.

## Review 2026-12-08T22:55Z

- Verdict: unsatisfied
- Reviewed: plan.md 58ec62848dd68116e8cabf4c43a7511fd473e7b8, spec.md e7881505f34c7ffa0efba08d367028b99cbf3b23, .specify/memory/constitution.md absent, design.md 50c0d477001513e85a715cfff0a0b84ad8a5768e, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md 0063da801013d120ecd2d3286ada05463d44cbee, docs/architecture/implementation-evidence-in-test-plan.md f597a7c8bbcaf6364ed3ad4e6972dfc608b26357, docs/architecture/implementation-evidence-below-planned-part.md ea6460f31547281abf8ca6d40b10e9b7f2aebb55, docs/architecture/pre-code-testing-review.md 15c848a27b67019a3aee10f3f08c099fb01bff40, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 9ffa6b37f758004cc6483567cdcdec3544da2308, data-model.md c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b, quickstart.md ff95bffa2b508ac0def4c33543466399376b12d7, contracts/testing-report.md 02543a8f302d27897eb0c2ff8598654bd82722b6, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md 865c1ead06e166f78178b93f103af1e2b1a52922, testing-review.md 719c381804b149c83b2bf4a39718df437ec5e724, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/testing-review/SKILL.md 3dbc6c6ca450449416a88dcfade18d102f61b568, wfctl/agents/skills/test-planning/references/plan-contract.md cbfd71d7f79001973ab736354d9d62eb447c741b, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 00f6cf82013cfdf3458a062e8b5b831d9fed83e3, wfctl/agents/skills/test-planning/SKILL.md 914d9494d6f0bf5b7621c3ded65cabbed2f4bf15, wfctl/agents/skills/fanning-out-code-review/SKILL.md 50b994fa8242dea75abd4f9e6fc32f80b02acf04, wfctl/agents/skills/opening-a-change/SKILL.md a0a8a50e022a1e1549d8022492cc88125f3f6108, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md b61492bdaccbe5d8914660636912e0655c0cf0e3, AGENTS.md b7b5c817b6bc27736963f643318ef350e2f9f190, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md 58ec62848dd68116e8cabf4c43a7511fd473e7b8 (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 5 · MINOR 4 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-043; PR-033 fixed) |
| Architecture and boundaries | Outstanding (PR-042, PR-044, PR-045) |
| Adversarial implementation and verification | Resolved (PR-034 fixed) |
| Testing adequacy | Outstanding (PR-035 to PR-041, carried from TR-001 to TR-007) |
| Security and reliability | Clear |

### Findings

- **PR-035, BLOCKER, open.** C2 reuses a custom-group ordering test, which
  doesn't show O8's defaults with no testing group or their skills (TR-001).
- **PR-036, BLOCKER, open.** FR-022's rule that a pre-code finding with
  `Decides` stays with the person it names has no obligation or case
  (TR-002).
- **PR-037, MAJOR, open.** FR-008's `Request changes` verdict rule is in no
  obligation, and C3 and C4 don't check the examples' verdicts (TR-003).
- **PR-038, MAJOR, open.** O51 is only a text check, and C10 seeds no
  supplemental case or `escalated:` `Gaps` row (TR-004).
- **PR-039, MAJOR, open.** Decision item 3 of
  `implementation-evidence-below-planned-part.md`, and `Case evidence` rows
  that name who decides, have no obligation (TR-005).
- **PR-040, MAJOR, open.** P6 says the change adds no fallback, but FR-022 and
  FR-023 add one (TR-006).
- **PR-045, MAJOR, open.** #878's merged `## Both modes` states three rules
  that FR-008, FR-009, and C12 contradict for the post-code mode, and the plan
  doesn't say which one the post-code section overrides. The plan also still
  names `## Post-code review` and treats #878 as unmerged.
- **PR-041, MINOR, open.** No obligation cites US2 scenario 5 (TR-007).
- **PR-042, MINOR, open.** Plan item 4 and research R2 cite the superseded
  `implementation-evidence-in-test-plan.md`.
- **PR-043, MINOR, open.** "Dependency and order" step 2 leaves out C26, and
  the rubric outline leaves out O51's two rules.
- **PR-044, MINOR, open.** `opening-a-change` Step 4 already names unanswered
  `Escalations` entries, so plan item 2 risks a second list beside it.
- **PR-033, MINOR, fixed.** Fixed by US1 scenario 5 and the R10 addendum.
- **PR-034, MINOR, fixed.** Fixed by O41 and C20 step 3.

## Review 2026-12-08T23:07Z

- Verdict: satisfied
- Reviewed: plan.md a2d4f48bd9609b243eca5dfa178684fa5c916712, research.md e4a0169c8f9a2c54d857a92c4da5d6fbe2106aa1, quickstart.md 5f4f038e754653faaf88b6b9dc470b5998c89881, test-plan.md 2d5e452707f409a2fc32e7fd85ef9e18524b542a, testing-review.md c48e84d0be25aed59a06e02c7720f1779baf5afb, spec.md e7881505f34c7ffa0efba08d367028b99cbf3b23, .specify/memory/constitution.md absent, design.md 50c0d477001513e85a715cfff0a0b84ad8a5768e, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md 0063da801013d120ecd2d3286ada05463d44cbee, docs/architecture/implementation-evidence-in-test-plan.md f597a7c8bbcaf6364ed3ad4e6972dfc608b26357, docs/architecture/implementation-evidence-below-planned-part.md ea6460f31547281abf8ca6d40b10e9b7f2aebb55, docs/architecture/pre-code-testing-review.md 15c848a27b67019a3aee10f3f08c099fb01bff40, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, data-model.md c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b, contracts/testing-report.md 02543a8f302d27897eb0c2ff8598654bd82722b6, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, wfctl/agents/skills/testing-review/SKILL.md 3dbc6c6ca450449416a88dcfade18d102f61b568, wfctl/agents/skills/test-planning/references/plan-contract.md cbfd71d7f79001973ab736354d9d62eb447c741b, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 00f6cf82013cfdf3458a062e8b5b831d9fed83e3, wfctl/agents/skills/test-planning/SKILL.md 914d9494d6f0bf5b7621c3ded65cabbed2f4bf15, wfctl/agents/skills/fanning-out-code-review/SKILL.md 50b994fa8242dea75abd4f9e6fc32f80b02acf04, wfctl/agents/skills/opening-a-change/SKILL.md a0a8a50e022a1e1549d8022492cc88125f3f6108, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md b61492bdaccbe5d8914660636912e0655c0cf0e3, AGENTS.md b7b5c817b6bc27736963f643318ef350e2f9f190, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md 58ec62848dd68116e8cabf4c43a7511fd473e7b8 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 3 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-047, PR-048) |
| Requirements and traceability | Outstanding (PR-047, PR-048, PR-049) |
| Architecture and boundaries | Outstanding (PR-046; PR-042, PR-044, PR-045 fixed) |
| Adversarial implementation and verification | Outstanding (PR-046) |
| Testing adequacy | Outstanding (PR-050, PR-051, PR-052; PR-035 to PR-041 fixed) |
| Security and reliability | Outstanding (PR-047, PR-052) |

### Findings

- **PR-046, MAJOR, open.** `## Both modes` still says the reviewer doesn't
  read the change's code, and the skill's intro and description still call
  the finding fields shared. The plan scopes only three rules.
- **PR-047, MAJOR, open.** `contracts/testing-report.md` rule 15 treats a
  pre-code finding with `Decides` as a note that changes no status, and no
  rule turns a `Case evidence` or `Gaps` row naming who decides into a
  finding, while O52 and O54 do.
- **PR-050, MAJOR, open.** No case shows a `WARNING` alone giving
  `Request changes`, and C10's text misstates what stands after the fix
  commit (TR-008).
- **PR-052, MAJOR, open.** C10's late case O6 carries no `escalated: <why>.
  Decides: maintainer` clause (TR-010).
- **PR-048, MINOR, open.** Plan item 2 and C16 drop FR-020's "template's last
  section" fallback, and item 2 says Step 4 names every open `Gaps` row where
  it names only `escalated:` ones.
- **PR-049, MINOR, open.** Research R1 still names `## Post-code review`, and
  R10 lacks the four rules the plan's rubric section added.
- **PR-051, MINOR, open.** P2 should name C10 beside C26 (TR-009).
- **PR-035 to PR-041, fixed.** Fixed by C2 and C27, O52, O53, O51 at
  walkthrough level, O54, P6's cases, and O11's C28.
- **PR-042 to PR-045, fixed.** Fixed by the superseding record's citations,
  C26 and C29 in step 2, item 2's single list, and the scoped `## Both modes`
  rules.

## Review 2026-12-08T23:17Z

- Verdict: satisfied
- Reviewed: plan.md 4788832023b18758d68c44346b1aae1da935cd7d, spec.md e7881505f34c7ffa0efba08d367028b99cbf3b23, .specify/memory/constitution.md absent, design.md 50c0d477001513e85a715cfff0a0b84ad8a5768e, docs/architecture/design/879-testing-report-shape.md cffd616c74937f0602bc2c5b19cede62f79f177c, docs/architecture/design/879-testing-findings-reconciliation.md 7177e4350b7f1fdf6c61f42ec98d9cffe045afba, docs/architecture/post-code-testing-review-group.md 0063da801013d120ecd2d3286ada05463d44cbee, docs/architecture/implementation-evidence-in-test-plan.md f597a7c8bbcaf6364ed3ad4e6972dfc608b26357, docs/architecture/implementation-evidence-below-planned-part.md ea6460f31547281abf8ca6d40b10e9b7f2aebb55, docs/architecture/pre-code-testing-review.md 15c848a27b67019a3aee10f3f08c099fb01bff40, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 843e92fc8902ac00e64368a58ba391d02ae6865b, data-model.md c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b, quickstart.md 29cf42fa4e985f615b30215ddb381fcdc2e686c3, contracts/testing-report.md d8ad6cad78f0037f1f9ce87e0a614592fbf1423e, contracts/testing-group-config.md 4472b41bc51d1688b71882add928158bff3c656a, test-plan.md 9985f527334609fe96b50bcdeae2be94de50b027, testing-review.md 08ead3681e929a463a45a108ebcde754cf4f2a5f, scans/clarify.md e56d92c0554a067feb70f1ea542b488f6ac10c27, tasks.md 524d21fc5671843092807ff34feb7fc2b4832d31, wfctl/agents/skills/testing-review/SKILL.md 3dbc6c6ca450449416a88dcfade18d102f61b568, wfctl/agents/skills/code-review/SKILL.md 9cfaadb03418ef8bae4698fa0bb499a373cc1d5a, wfctl/agents/skills/test-planning/references/plan-contract.md cbfd71d7f79001973ab736354d9d62eb447c741b, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 00f6cf82013cfdf3458a062e8b5b831d9fed83e3, wfctl/agents/skills/test-planning/SKILL.md 914d9494d6f0bf5b7621c3ded65cabbed2f4bf15, wfctl/agents/skills/fanning-out-code-review/SKILL.md 50b994fa8242dea75abd4f9e6fc32f80b02acf04, wfctl/agents/skills/opening-a-change/SKILL.md a0a8a50e022a1e1549d8022492cc88125f3f6108, .github/pull_request_template.md 630915432028a1f9a4bad506564e6858feb47840, docs/reference.md b61492bdaccbe5d8914660636912e0655c0cf0e3, AGENTS.md b7b5c817b6bc27736963f643318ef350e2f9f190, wfctl/agents/trackers/github.json 9fa54afd89257fd46fa7f82d89140dfd5a59a88d, plan-review.plan.md a2d4f48bd9609b243eca5dfa178684fa5c916712 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 3 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/879-post-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-054) |
| Requirements and traceability | Resolved (PR-047, PR-048, PR-049 fixed) |
| Architecture and boundaries | Outstanding (PR-054; PR-046 fixed) |
| Adversarial implementation and verification | Outstanding (PR-055) |
| Testing adequacy | Outstanding (PR-053; PR-050 to PR-052 fixed) |
| Security and reliability | Resolved (PR-047, PR-052 fixed) |

### Findings

- **PR-053, MINOR, open.** P4 says the post-code rules replace three shared
  rules where O55 and C29 say four (TR-011). PR-054's fix closes it, since
  three is the right count for `## Both modes`.
- **PR-054, MINOR, open.** plan.md places `### What it doesn't do` under
  `## Both modes`, but the shipped skill has it under `## Pre-code mode`, and
  the plan's counts disagree.
- **PR-055, MINOR, open.** Contract rules 15 and 19 give no severity floor to
  a `Decides` finding whose obligation isn't unresolved, so a `NIT` could end
  `Approve` with a maintainer's question open. The FR-025 stop still fires.
- **PR-046 to PR-052, fixed.** Fixed by T009's description rewrite and C29,
  contract rules 15 and 19, item 2's fallback, R1 and R10, the warning-only
  example, P2's C10, and O6's late-case clause.


# Plan review scan for #877

## Review 2026-12-01T02:13Z

- Verdict: unsatisfied
- Reviewed: plan.md 8a65ea08905e8ca7ae968818dfae2def95a561c4, spec.md 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf, .specify/memory/constitution.md absent, design.md 4cb5454bcc4a1aa825f5876b087933b6b776d6c2, docs/architecture/design/877-plan-records-input-identity.md f0569dc9b6ecf989ebe7da27481dc241d73837d2, docs/architecture/test-plan-in-spec-folder.md 6fd37e86352a8bf651dc65441d9a9c334a89b975, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 95b3b1b04b033e553bb50ba67a3760b228233028, data-model.md 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6, contracts/test-plan-contract.md 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 5 · MINOR 6 · Fixed since the earlier review: 0
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-006, PR-008, PR-010, PR-011) |
| Architecture and boundaries | Outstanding (PR-001, PR-003, PR-005, PR-012) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-007, PR-009) |
| Security and reliability | Outstanding (PR-002, PR-007 on reliability; security doesn't apply, since the change is markdown agents read and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-001, BLOCKER, open.** The plan has the `plan-review` skill write the test plan's `Assessment` verdict, which breaks the skill's read-only boundaries and `plan-review-boundaries`. Stands because the plan neither amends the record nor moves the write to the `/plan-review` wrapper.
- **PR-002, MAJOR, open.** `Assessment` records no identity for the plan it judged, so a verdict survives a later refinement and reads as current.
- **PR-003, MAJOR, open.** The speckit wrappers' `allowed-tools` don't grant `cat`, `git hash-object`, or (for several) `wfctl issue view`, and the plan changes no frontmatter, so the identity recompute can't run unattended.
- **PR-004, MAJOR, open.** The quickstart doesn't exercise decompose (SC-005, US4), tasks tagging, implement stopping, the assessment, design passes step 4, or a missing plan.
- **PR-005, MAJOR, open.** Cases 1 and 2 run on this branch would write into #877's spec folder and hash today's files rather than the historical commits, and the quickstart gives no setup for either.
- **PR-006, MAJOR, open.** FR-014 hands obligations to #872's guidance, which hasn't shipped, and the plan defines no interim behavior or handoff content.
- **PR-007, MINOR, open.** The issue's identity also hashes board status and linked-issue lines, so routine issue edits stop implement.
- **PR-008, MINOR, open.** An Inputs path has no rule for which root it's relative to.
- **PR-009, MINOR, open.** `_completion.py` keeps an `[O1, O4]` tag in a task's identity, contradicting "adds no field wfctl reads".
- **PR-010, MINOR, open.** FR-006 asks for policy-added families, but the testing policy has no place for them and the plan doesn't say where to look.
- **PR-011, MINOR, open.** The plan doesn't say how this feature's own `test-plan.md` is bootstrapped before the skill exists.
- **PR-012, MINOR, open.** `test-planning` isn't in `_MIRRORED_SKILLS` in `wfctl/cli.py`, so a `Skill` call to it may be refused, and adding it is a Python change the plan rules out.

## Review 2026-12-01T03:48Z

- Verdict: satisfied
- Reviewed: plan.md e2e8fb0080812fc368b4ad80e0226f9aaa4669f4, spec.md 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf, .specify/memory/constitution.md absent, design.md 4cb5454bcc4a1aa825f5876b087933b6b776d6c2, docs/architecture/design/877-plan-records-input-identity.md f0569dc9b6ecf989ebe7da27481dc241d73837d2, docs/architecture/test-plan-in-spec-folder.md 6fd37e86352a8bf651dc65441d9a9c334a89b975, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 95b3b1b04b033e553bb50ba67a3760b228233028, data-model.md 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6, contracts/test-plan-contract.md 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, plan-review.plan.md 8a65ea08905e8ca7ae968818dfae2def95a561c4 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 7 · MINOR 9 · Fixed since the earlier review: 1
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-006, PR-008, PR-010, PR-011, PR-014, PR-016) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-012, PR-013; PR-001 fixed) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-007, PR-009, PR-015) |
| Security and reliability | Outstanding (PR-002, PR-007, PR-013 on reliability; security doesn't apply, since the change is markdown agents read and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by `plan.md §Where plan review's part goes`, which moves the `Assessment` write to the `/plan-review` command and leaves the skill unedited.
- **PR-002, MAJOR, open.** `Assessment` records no identity for the test plan it judged, so a later refinement leaves an old verdict that reads as current.
- **PR-003, MAJOR, open.** The wrappers' `allowed-tools`, now including `/plan-review`'s, don't grant `cat` or `wfctl issue view`, which the identity recompute needs.
- **PR-004, MAJOR, open.** The quickstart doesn't exercise decompose, tasks, implement stopping, design passes step 4, a missing plan, or the new `Assessment` step.
- **PR-005, MAJOR, open.** Cases 1 and 2 would write into this feature's spec folder and hash today's files, not the historical commits.
- **PR-006, MAJOR, open.** The plan doesn't say what implement hands obligations to while #872's guidance doesn't exist.
- **PR-013, MAJOR, open.** The command writes into `test-plan.md` after the review recorded its identity, so a later run's input check picks review over revise and spends a review round.
- **PR-014, MAJOR, open.** The plan makes a missing `test-plan.md` a finding, where FR-017 says a step that finds no plan stops and runs `test-planning`.
- **PR-007, MINOR, open.** Board moves and linked issues change the issue's hash.
- **PR-008, MINOR, open.** An `Inputs` path has no rule for which root it's relative to.
- **PR-009, MINOR, open.** `[O1]` tags enter the task identity wfctl matches on.
- **PR-010, MINOR, open.** Nothing says where the skill finds policy-added failure families.
- **PR-011, MINOR, open.** The bootstrap order for this feature's own `test-plan.md` is unstated.
- **PR-012, MINOR, open.** `test-planning` isn't in `_MIRRORED_SKILLS`.
- **PR-015, MINOR, open.** Who writes `Assessment`, in what order, and what happens on a missing heading or an interrupted run are unstated.
- **PR-016, MINOR, open.** `research.md` R5, R7, and R8 item 4 still name the skill.

## Review 2026-12-01T04:12Z

- Verdict: satisfied
- Reviewed: plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca, spec.md 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf, .specify/memory/constitution.md absent, design.md 4cb5454bcc4a1aa825f5876b087933b6b776d6c2, docs/architecture/design/877-plan-records-input-identity.md f0569dc9b6ecf989ebe7da27481dc241d73837d2, docs/architecture/test-plan-in-spec-folder.md 6fd37e86352a8bf651dc65441d9a9c334a89b975, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 95b3b1b04b033e553bb50ba67a3760b228233028, data-model.md 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6, contracts/test-plan-contract.md 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, plan-review.plan.md e2e8fb0080812fc368b4ad80e0226f9aaa4669f4 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 9 · Fixed since the earlier review: 1
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-006, PR-008, PR-010, PR-011, PR-016, PR-017; PR-014 fixed) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-012, PR-013) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-007, PR-009, PR-015) |
| Security and reliability | Outstanding (PR-002, PR-007, PR-013, PR-017 on reliability; security doesn't apply, since the change is markdown agents read and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-014, MAJOR, fixed.** Fixed by `plan.md §Where plan review's part goes` item 1, which now stops the command and runs `/test-planning` when `test-plan.md` is missing.
- **PR-017, MINOR, open.** The plan doesn't say how the missing-plan stop ends: whether the run goes on into the review, whether it writes a scan section, or what grant lets the command run `/test-planning`.
- **PR-002, PR-003, PR-004, PR-005, PR-006, PR-013, MAJOR, open.** Unchanged since the review at 03:48Z. PR-002 is tracked as #912.
- **PR-007 to PR-012, PR-015, PR-016, MINOR, open.** Unchanged since the review at 03:48Z.

## Review 2026-12-01T13:26Z

- Verdict: satisfied
- Reviewed: plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca, spec.md 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf, .specify/memory/constitution.md absent, design.md 4cb5454bcc4a1aa825f5876b087933b6b776d6c2, docs/architecture/design/877-plan-records-input-identity.md f0569dc9b6ecf989ebe7da27481dc241d73837d2, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 95b3b1b04b033e553bb50ba67a3760b228233028, data-model.md 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6, contracts/test-plan-contract.md 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, test-plan.md 6203b89ab7a97c568698b9d5dcb6d50547462b18, plan-review.plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 11 · Fixed since the earlier review: 0
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-018) |
| Requirements and traceability | Outstanding (PR-010, PR-016, PR-019) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-006, PR-009, PR-012) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-007, PR-008, PR-011, PR-013, PR-015, PR-017) |
| Security and reliability | Outstanding (PR-002, PR-007, PR-013, PR-017 on reliability; security doesn't apply, since the change is markdown agents read and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-018, MINOR, open.** `test-plan.md`'s `Inputs` row for `docs/architecture/test-plan-in-spec-folder.md` records `6fd37e…`, and the accepted record now hashes to `ed4ccfd…`. Stands because no step refreshed the row after the record was accepted.
- **PR-019, MINOR, open.** No obligation in `test-plan.md` cites SC-001, SC-002, SC-003, SC-006, or User Story 2 scenario 5. Stands because no case checks that the exemption example has no obligations, that the cross-boundary example traces every requirement, or that a no-spec plan's `Assessment` reads as pending.
- **PR-002, PR-003, PR-004, PR-005, PR-006, PR-013, MAJOR, open.** Unchanged since the review at 04:12Z. PR-002 is tracked as #912.
- **PR-007 to PR-012, PR-015 to PR-017, MINOR, open.** Unchanged since the review at 04:12Z. The only changed input, the record's move from proposed to accepted, raises no new finding.

## Review 2026-12-01T13:38Z

- Verdict: satisfied
- Reviewed: plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca, spec.md 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf, .specify/memory/constitution.md absent, design.md 4cb5454bcc4a1aa825f5876b087933b6b776d6c2, docs/architecture/design/877-plan-records-input-identity.md f0569dc9b6ecf989ebe7da27481dc241d73837d2, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 95b3b1b04b033e553bb50ba67a3760b228233028, data-model.md 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6, contracts/test-plan-contract.md 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, test-plan.md f25a07b74b457c8aa5dadd87b670b5967bc86a70, plan-review.plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 9 · Fixed since the earlier review: 2
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-018 fixed) |
| Requirements and traceability | Outstanding (PR-010, PR-016; PR-019 fixed) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-006, PR-009, PR-012) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-007, PR-008, PR-011, PR-013, PR-015, PR-017) |
| Security and reliability | Outstanding (PR-002, PR-007, PR-013, PR-017 on reliability; security doesn't apply, since the change is markdown agents read and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-018, MINOR, fixed.** Fixed by `test-plan.md §Inputs`, whose row for `docs/architecture/test-plan-in-spec-folder.md` now records `ed4ccfd…`, the record's current identity.
- **PR-019, MINOR, fixed.** Fixed by `test-plan.md §Obligations` O24 (SC-001) and O25 (User Story 2, scenario 5), with cases C20 and C21, and by SC-002, SC-003, and SC-006 cited on O5, O7, and O19.
- **PR-002, PR-003, PR-004, PR-005, PR-006, PR-013, MAJOR, open.** Unchanged since the review at 13:26Z. PR-002 is tracked as #912.
- **PR-007 to PR-012, PR-015 to PR-017, MINOR, open.** Unchanged since the review at 13:26Z.

## Review 2026-12-02T13:56Z

- Verdict: unsatisfied
- Reviewed: plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca, spec.md 61e04d20f231616892dd1ccf217b9d5d55edfc36, .specify/memory/constitution.md absent, design.md 22022b016469baecf629bfbf67a48baee0f97dd5, docs/architecture/design/877-plan-records-input-identity.md 91f542eab449ea71c968a9d93bccb675c7aba087, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 402ccab67dc93c46e317d0ace1779f4ccc7f680f, data-model.md 2137046ad7a274d118e0869e54216b685787a99e, contracts/test-plan-contract.md 038df5f16bc65e41d49b2e4ca92dc729777e7a8e, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, test-plan.md 2e7bca2eb59a69601e6acfaf92ada6a1ff3d973e, plan-review.plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 7 · MINOR 11 · Fixed since the earlier review: 1
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-022) |
| Requirements and traceability | Outstanding (PR-010, PR-016, PR-020, PR-023, PR-024) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-006, PR-009, PR-012, PR-021) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-008, PR-011, PR-013, PR-015, PR-017; PR-007 fixed) |
| Security and reliability | Outstanding (PR-002, PR-013, PR-017, PR-021 on reliability; security doesn't apply, since the change adds one read-only tracker verb and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-020, BLOCKER, open.** `plan.md §Summary` and `§Constraints` say the change adds no Python and no command, citing FR-019, and `§Project Structure` lists neither `wfctl/tracker/_tracker.py` nor `wfctl/agents/trackers/github.json`. `spec.md` FR-009 and FR-019 now require the `content` verb. Stands because the plan contradicts the spec it implements.
- **PR-021, MAJOR, open.** The plan says nothing about a step that can't run `content`, such as one on an old tracker config, a non-GitHub tracker, or an older installed wfctl. The command prints a notice, exits 0, and the pipe hashes the notice. Stands because the shipped contract and release note cover it, and the plan doesn't.
- **PR-022, MINOR, open.** `test-plan.md §Inputs` has no row for either design record the plan draws on, including `877-plan-records-input-identity.md`, which O21 cites and which was amended. Its Assumptions still name `wfctl issue view 877`.
- **PR-023, MINOR, open.** The record's failed-lookup stop has no obligation in `test-plan.md`, and two existing tests that observe it aren't listed as cases.
- **PR-024, MINOR, open.** `design.md §Recommended Direction` still says wfctl's code doesn't change.
- **PR-007, MINOR, fixed.** Fixed by `spec.md` FR-009, the input identity record, `research.md` R4, and `github.json`, which now hash the issue's title and body alone.
- **PR-002, PR-003, PR-004, PR-005, PR-006, PR-013, MAJOR, open.** Unchanged since the review at 13:38Z. PR-002 is tracked as #912.
- **PR-008 to PR-012, PR-015 to PR-017, MINOR, open.** Unchanged since the review at 13:38Z.

## Review 2026-12-02T14:01Z

- Verdict: satisfied
- Reviewed: plan.md 340d91e9c0da3e3eaa1465e28815542ee69bd47b, spec.md 61e04d20f231616892dd1ccf217b9d5d55edfc36, .specify/memory/constitution.md absent, design.md 22022b016469baecf629bfbf67a48baee0f97dd5, docs/architecture/design/877-plan-records-input-identity.md 91f542eab449ea71c968a9d93bccb675c7aba087, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105, AGENTS.md 32bf044a559458eddf17da728138cfdcf0dc098e, research.md 402ccab67dc93c46e317d0ace1779f4ccc7f680f, data-model.md 2137046ad7a274d118e0869e54216b685787a99e, contracts/test-plan-contract.md 038df5f16bc65e41d49b2e4ca92dc729777e7a8e, quickstart.md d63bbd7e359530dc6f138de7767a1f3ac9f9adea, scans/clarify.md 12f0ce4863a15e7a65740178912621ab8f7bb2ff, test-plan.md 9b423e7f7bb7c91cc448d1114e3377ec14f3b627, plan-review.plan.md adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 7 · MINOR 12 · Fixed since the earlier review: 1
- Detail: /workspaces/wfctl-specs/877-test-planning/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-022) |
| Requirements and traceability | Outstanding (PR-010, PR-016, PR-023, PR-024, PR-025; PR-020 fixed) |
| Architecture and boundaries | Outstanding (PR-003, PR-005, PR-006, PR-009, PR-012, PR-021) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-008, PR-011, PR-013, PR-015, PR-017) |
| Security and reliability | Outstanding (PR-002, PR-013, PR-017, PR-021 on reliability; security doesn't apply, since the change adds one read-only tracker verb and touches no authorization, secrets, or sensitive data) |

### Findings

- **PR-020, BLOCKER, fixed.** Fixed by `plan.md §Summary`, `§Technical Context`, `§Constitution Check`, and `§Project Structure`, which now name the `content` verb as FR-019's exception and list the tracker files and `tests/test_tracker.py`.
- **PR-025, MINOR, open.** The plan doesn't list three edits the branch makes: the plan-review skill and its report format switch to the `cat | git hash-object --stdin` pipe, `wfctl/_evidence.py` and `wfctl/_plan_review.py` change a comment and a docstring, and the Scale/Scope counts leave out the tracker files and `tests/test_tracker.py`. None changes behavior.
- **PR-002, PR-003, PR-004, PR-005, PR-006, PR-013, PR-021, MAJOR, open.** Unchanged since the review at 13:56Z. PR-002 is tracked as #912.
- **PR-008 to PR-012, PR-015 to PR-017, PR-022 to PR-024, MINOR, open.** Unchanged since the review at 13:56Z, with PR-022's stale Assumptions line fixed and its two record rows still missing.

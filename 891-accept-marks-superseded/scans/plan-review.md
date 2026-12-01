# Plan review scan for #891

## Review 2026-12-01T02:06Z

- Verdict: satisfied
- Reviewed: plan.md 7142ec584a9da9e722156cafc517f083efadc0d5, spec.md e2d82285f022cd994eb74dc1d1f770e46e66040c, .specify/memory/constitution.md absent, design.md 2fab412a9ccb7013bbc0dec624d75a8806aaa02a, docs/architecture/accept-supersedes-predecessor.md a20464771e06efc9ce4bf806da3740934bc49b38, docs/architecture/records-hold-testing-policy.md dea5be22e29879e4149f2573467845cf8fe19718, research.md a9917150c22141e3db746a33bf29dbba36ec79e9, data-model.md 948c929f67b0e9696edc4ee9d3a2fb798cdb0c28, contracts/accept-output.md 55f482212778afbe6c6477fc43311d32de9cc804, quickstart.md 4b698b47c294c411a364cb682f25953487974a9f, scans/clarify.md 8496529da00b0ec3e194b22d953d48b7395de1e8, wfctl/arch/_records.py c36a4ee0afe8ad38db3f3e256309fd9b104b809d, wfctl/arch/__init__.py 8c50858cc8cd97e960b034e1c7473f0521ddbf48, wfctl/cli.py 91cddfb3e40ecbac1c7d707b8cb8900514f55342, wfctl/agents/skills/testing-strategy/SKILL.md 3c40f1710502e2fb81118579a52eaf1aa00e832d, wfctl/agents/skills/architecture-decisions/SKILL.md e21bab172b9f89433cd60150db3c6af862a335b0, wfctl/agents/skills/code-review/SKILL.md f11cb15f6ebc131af735f0d4cf8c6a95ede21fc4, tests/test_arch_accept.py 6db103ab7f7c0c125fef027f21662badaf18a749, tests/test_arch_accept_dry_run.py cb9644b085b68ec882a61ac587ee107a85744560, tests/test_arch_records.py 50c26a98592111da9ceec568cf9ae73e02d955c4, tests/test_testing_strategy_skill.py f69e8645b98c3cd21f0874fae60ead2f209a4040
- Review type: full (no earlier review)
- Open: BLOCKER 0 · MAJOR 1 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /workspaces/wfctl-specs/891-accept-marks-superseded/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-002, PR-003) |
| Architecture and boundaries | Outstanding (PR-001, PR-006, PR-007) |
| Adversarial implementation and verification | Outstanding (PR-004, PR-005, PR-008) |
| Security and reliability | Outstanding (PR-001) |

### Findings

- **PR-001, MAJOR, open.** Open PR #907 moves the accept body into `_accept_record(..., agent=)` and adds `wfctl arch agent-accept`. Stands because neither the spec nor the plan says whether an agent-run accept marks a record a person accepted as superseded, and the claim that the two PRs merge in either order is untested.
- **PR-002, MINOR, open.** `code-review/SKILL.md` line 53 and docstrings in `tests/test_testing_strategy_skill.py` (lines 352 and 502 - 504) still say /testing-strategy marks the old policy. Stands because `plan.md §Skills` names neither file.
- **PR-003, MINOR, open.** `testing-strategy/SKILL.md` lines 71, 311, 324, and 351 depend on section 7, and two of them don't cite it by number. Stands because `plan.md §Skills` doesn't list them or say whether sections 8 - 12 are renumbered.
- **PR-004, MINOR, open.** A refusal appended to `blockers` prints before the `kind_refusals` lines, and the location line names the revision's path. Stands because `plan.md §arch_accept_cmd` step 2 says the refusal prints after all of the revision's problems.
- **PR-005, MINOR, open.** The failed-write path prints `<reason>`. Stands because the plan doesn't say whether the reason gets `_arch_location` path shortening, or how a test forces the `OSError` or `ValueError`.
- **PR-006, MINOR, open.** `_arch.accept` itself never checks the predecessor. Stands because the plan doesn't state that callers other than the CLI skip the check.
- **PR-007, MINOR, open.** The proposed record `accept-supersedes-predecessor.md` refuses an accepted record with no status line, which can't happen, and always names the successor of an already superseded record, while US3 scenario 4 names none. Stands because the record and the clarified spec disagree on two cases.
- **PR-008, MINOR, open.** SC-002 expects a two-line diff to the older record. Stands because the diff has three lines when the older record doesn't end in a newline.

## Review 2026-12-01T02:17Z

- Verdict: satisfied
- Reviewed: plan.md 29434f53d015da1d7ddac09619a0343d0e994a3c, spec.md e2d82285f022cd994eb74dc1d1f770e46e66040c, .specify/memory/constitution.md absent, design.md 2fab412a9ccb7013bbc0dec624d75a8806aaa02a, docs/architecture/accept-supersedes-predecessor.md a20464771e06efc9ce4bf806da3740934bc49b38, docs/architecture/records-hold-testing-policy.md dea5be22e29879e4149f2573467845cf8fe19718, research.md a9917150c22141e3db746a33bf29dbba36ec79e9, data-model.md 948c929f67b0e9696edc4ee9d3a2fb798cdb0c28, contracts/accept-output.md 55f482212778afbe6c6477fc43311d32de9cc804, quickstart.md 4b698b47c294c411a364cb682f25953487974a9f, scans/clarify.md 8496529da00b0ec3e194b22d953d48b7395de1e8, wfctl/arch/_records.py c36a4ee0afe8ad38db3f3e256309fd9b104b809d, wfctl/arch/__init__.py 8c50858cc8cd97e960b034e1c7473f0521ddbf48, wfctl/cli.py 91cddfb3e40ecbac1c7d707b8cb8900514f55342, wfctl/agents/skills/testing-strategy/SKILL.md 3c40f1710502e2fb81118579a52eaf1aa00e832d, wfctl/agents/skills/architecture-decisions/SKILL.md e21bab172b9f89433cd60150db3c6af862a335b0, wfctl/agents/skills/code-review/SKILL.md f11cb15f6ebc131af735f0d4cf8c6a95ede21fc4, tests/test_arch_accept.py 6db103ab7f7c0c125fef027f21662badaf18a749, tests/test_arch_accept_dry_run.py cb9644b085b68ec882a61ac587ee107a85744560, tests/test_arch_records.py 50c26a98592111da9ceec568cf9ae73e02d955c4, tests/test_testing_strategy_skill.py f69e8645b98c3cd21f0874fae60ead2f209a4040, plan-review.plan.md 7142ec584a9da9e722156cafc517f083efadc0d5 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 6 · Fixed since the earlier review: 1
- Detail: /workspaces/wfctl-specs/891-accept-marks-superseded/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-003) |
| Architecture and boundaries | Outstanding (PR-001, PR-006, PR-007) |
| Adversarial implementation and verification | Outstanding (PR-004, PR-005, PR-008) |
| Security and reliability | Outstanding (PR-001) |

### Findings

- **PR-001, MAJOR, open.** Neither the spec nor the plan says whether an accept run through PR #907's `agent-accept` marks the older record. Stands because the plan is unchanged on it, and T032 only sends the question to the maintainer.
- **PR-002, MINOR, fixed.** Fixed by `plan.md §Skills`, which now names `code-review/SKILL.md` line 53 and the two test docstrings, and `§Project Structure`, which lists both files.
- **PR-003, MINOR, open.** `plan.md §Skills` now says sections 8 - 12 keep their numbers. Stands because "the lines that send the reader to it" doesn't cover `testing-strategy/SKILL.md` lines 311 and 324, which only T022 names.
- **PR-004, MINOR, open.** Step 2 now puts the supersedes line after the `accept_blockers` lines and before the `kind_refusals` lines. Stands because the plan doesn't say that the location line after the header names the revision's path, which only tasks.md says.
- **PR-005, MINOR, open.** Stands because the plan doesn't say whether the failed-write reason is path-shortened or what a test patches to force the failure. T010 and T011 settle both.
- **PR-006, MINOR, open.** Stands because the plan doesn't record that a caller of `_arch.accept` other than the CLI skips the predecessor check. T004 puts it in a docstring.
- **PR-007, MINOR, open.** Stands because `accept-supersedes-predecessor.md` still words two cases differently from the clarified spec. T028 amends it.
- **PR-008, MINOR, open.** Stands because the plan and spec don't cover the SC-002 diff for an older record with no final newline. T008 covers it with fixtures.

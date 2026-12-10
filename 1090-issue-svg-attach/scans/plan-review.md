# Plan review scan for #1090

## Review 2026-12-09T22:21Z

- Verdict: unsatisfied
- Reviewed: plan.md 00499a054a17d23532bcb5ef15cb3a1884427ad4, spec.md 8fb6ea1a04a35a68b66ea8dc3a17d5879b844142, .specify/memory/constitution.md absent, design.md 6bd0b1f17a471f76eb75e8f127e87d15212b273e, docs/architecture/backend-tracker-attaches-drawings.md 5f0976bf74762fbf455af524fc56f9a7464b5ea9, docs/architecture/design/1090-attach-after-write.md ffe12ceacfb764137351e69bff6d10008e9de2cc, research.md df1d6e950c58ce31b33d195a09eca87ebb2c66bf, data-model.md 987560dbb5ff2f3553de82aa0f157f30e5d95ece, quickstart.md a9b156cb39db2918016fba460c48516aa4d9d7a4, contracts/cli.md 031c67638f44f132937f8c60f793e9cc8f1401dd, test-plan.md f85b50ac8074fa58e033dbc162ca06a974448e9c, testing-review.md 15c32c5b1051ce5e0f3d26bc8398c50edf4d36af
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 2 · MAJOR 8 · MINOR 9 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1090-issue-svg-attach/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-018) |
| Requirements and traceability | Outstanding (PR-017) |
| Architecture and boundaries | Outstanding (PR-013, PR-014) |
| Adversarial implementation and verification | Outstanding (PR-010, PR-011, PR-012, PR-016, PR-019) |
| Testing adequacy | Outstanding (PR-001 to PR-009, carried from TR-001 to TR-009) |
| Security and reliability | Outstanding (PR-015) |

### Findings

- **PR-001, BLOCKER, open.** Carried from TR-001. FR-004 states `unsupported` for a backend with `attach` but no `content`, and no obligation tests it, because E1 still holds the outcome as an escalation.
- **PR-010, BLOCKER, open.** An `attach` with no `--body-file` reads the body through `content`, which prints the title and the body. The plan writes that text back as the body, so every retry puts the title into the body.
- **PR-002 to PR-009, MAJOR and MINOR, open.** Carried from TR-002 to TR-009, as the report lists them.
- **PR-011 to PR-019, MAJOR and MINOR, open.** These cover a `create` that files the issue and still exits 1, the missing preflight in the plan's steps, `create`'s first output line as a new backend contract, where the attach actions are recorded, `--security` and the temporary file's permissions, the SVG start check, untraced data-model rules, the case count, and the unverified PR-side rewrite.

## Review 2026-12-09T23:21Z

- Verdict: satisfied
- Reviewed: plan.md d72893cf4820d5411539e7bdf876c1fd9f2f1fe1, spec.md 2af061618e2b0625bdf3df32235604abb8cde1b7, .specify/memory/constitution.md absent, design.md 55490d80d75f832a21eda1f6da5f302ec0d1d9c2, docs/architecture/backend-tracker-attaches-drawings.md 5f0976bf74762fbf455af524fc56f9a7464b5ea9, docs/architecture/design/1090-attach-after-write.md 20caad057e03d84360a0676633fb7061597a82ec, research.md f1b08edbd3481f564b8743fae4f31aca35c3f009, data-model.md ede70c1637c156563327474a457b212563fb53d2, quickstart.md a9b156cb39db2918016fba460c48516aa4d9d7a4, contracts/cli.md 5fc66a2963eed1ff9f53563f2464db662827377a, test-plan.md 8a274f8c9c7c04100133e7089dd2e55cd33b3da6, testing-review.md 891d256f6c1cbedce15c9db3f4060c8aa84f2bee, plan-review.plan.md 00499a054a17d23532bcb5ef15cb3a1884427ad4 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 7 · Fixed since the earlier review: 17
- Detail: /home/pfms/wfctl-specs/1090-issue-svg-attach/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-018 fixed) |
| Requirements and traceability | Outstanding (PR-017) |
| Architecture and boundaries | Outstanding (PR-014, PR-025) |
| Adversarial implementation and verification | Outstanding (PR-023, PR-024, PR-026, PR-027, PR-028) |
| Testing adequacy | Outstanding (PR-020, PR-021, PR-022, carried from TR-010 to TR-012) |
| Security and reliability | Resolved (PR-015 fixed) |

### Findings

- **PR-001 and PR-010, BLOCKER, fixed.** PR-001 is fixed by O23 and C25 with the maintainer's answer to E1. PR-010 is fixed by research R8, which reads the body after the first blank line of `content`.
- **PR-002 to PR-009, PR-011 to PR-013, PR-015, PR-016, PR-018, PR-019, fixed.** Each is fixed by the spec, research, data-model, contract, plan, or test plan edit the report names.
- **PR-020 to PR-028, PR-014, PR-017, MAJOR and MINOR, open.** These cover a non-SVG `.svg` with no case, the `scaffold-tracker` and GitHub `content` rows missing from the test plan, a retry line that loses the body file's folder, `content` output with no blank line, the recorded-verbs note, the untraced alt-text rules, `preflight` missing from the exports, the temporary file and `--security` cases, the `design.md` output sketch, and the first line of a failed `create`.

## Review 2026-12-09T23:26Z

- Verdict: satisfied
- Reviewed: plan.md 3768dfce145b47eb7cc9870e7a0125b8ca493e20, spec.md 917f1eb50fd5225e71893360f8d3b95308d544ca, .specify/memory/constitution.md absent, design.md fc231461e544e69999394f8d886356338e12c7b9, docs/architecture/backend-tracker-attaches-drawings.md 5f0976bf74762fbf455af524fc56f9a7464b5ea9, docs/architecture/design/1090-attach-after-write.md 20caad057e03d84360a0676633fb7061597a82ec, research.md 9ab22a9c2cc9f6937d9d9358d036afaa3f35d4b9, data-model.md d8fba8169ae4160e63aa29c215ba9cd39c9b0241, quickstart.md a9b156cb39db2918016fba460c48516aa4d9d7a4, contracts/cli.md cf6524eb63206f26dc15bf2c8bac8ad8a25732ad, test-plan.md 86e68b1725e0444664ddddf83990d50dd60411a3, testing-review.md af9da66a04d930031f237bbec55f7bb1efef888d, plan-review.plan.md d72893cf4820d5411539e7bdf876c1fd9f2f1fe1 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 5 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1090-issue-svg-attach/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-029) |
| Architecture and boundaries | Outstanding (PR-025) |
| Adversarial implementation and verification | Outstanding (PR-028, PR-031) |
| Testing adequacy | Outstanding (PR-030, carried from TR-013) |
| Security and reliability | Resolved (PR-026 fixed) |

### Findings

- **PR-014, PR-017, PR-020 to PR-024, PR-026, PR-027, fixed.** Each is fixed by the edits the report names.
- **PR-025, MINOR, open.** Research R7's export list omits `preflight`, which the plan's list includes.
- **PR-028, MINOR, open.** The output of a failed `edit --attach` isn't defined the way a failed `create` is.
- **PR-029, MINOR, open.** The `content` shape (title, blank line, body) isn't stated in FR-013 or the level-3 record.
- **PR-030, MINOR, open.** Carried from TR-013: no case runs `edit --attach` with a failing `attach`.
- **PR-031, MINOR, open.** `issue attach` with no body file reads `content` before `check_drawing`, which conflicts with "before any backend call".

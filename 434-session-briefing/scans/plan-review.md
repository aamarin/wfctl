# Plan review scan for #434

## Review 2026-12-14T13:09Z

- Verdict: unsatisfied
- Reviewed: plan.md a84285bfb356d77aa56cb71838de7ce25eba4aa4, spec.md fe623df086b8af6af157e20b6c93c045efb5f721, .specify/memory/constitution.md absent, design.md 72a568d97b14b5cf68eb426cf51c1781b3298699, research.md 704a69d221f254065003fe9d7c38462333b94096, data-model.md 13d7e1d4fbf38a6d52abe42652e43f8dba8b4d12, quickstart.md aaf6bc68cf3be8b89e86f3638854dc0b814cfcdf, contracts/session-report.md dca6d1d248f23f018cadaa8281c5a9f6c8a05a37, test-plan.md 1ab83858b6bf30b0ffe613f39df18d70d7f63340, testing-review.md 7bc9fd4072d8f781a199a50a33b2f14c849e1266, docs/architecture/session-report-names-start-route.md 4992bdc96837e66f11d6705191b2983cf881f8af, docs/architecture/session-briefing-covers-notices.md c4bc211819c9a8001f2928396e8cfbdb72fb5dcb, docs/architecture/session-start-reads-branch-progress.md 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 2 · MAJOR 14 · MINOR 9 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/434-session-briefing/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-018, PR-024, PR-025) |
| Requirements and traceability | Outstanding (PR-018, PR-024, PR-025) |
| Architecture and boundaries | Outstanding (PR-018, PR-022) |
| Adversarial implementation and verification | Outstanding (PR-019, PR-020, PR-021, PR-023) |
| Testing adequacy | Outstanding (PR-001 to PR-017, carried from TR-001 to TR-017) |
| Security and reliability | Outstanding (PR-008, PR-019, PR-021, PR-022) |

### Findings

- **PR-001, BLOCKER, open.** Carried from TR-001. No obligation or completion criterion in `test-plan.md` traces SC-001, which caps steps 7 and 8 of the shipped skill at 4,424 characters. It stands because no case would fail if the rewrite came out longer.
- **PR-018, BLOCKER, open.** The step 8 rewrite in `plan.md` and FR-008 leaves the agent two calls and drops the third: ask, naming the mismatch, when the evidence disagrees. The accepted `session-start-reads-branch-progress` record grants that call, #1172's second acceptance criterion says step 8 routes as it does today, and the existing test `test_the_issue_row_asks_when_the_evidence_disagrees` pins it. It stands because the plan contradicts an accepted record.
- **PR-002 to PR-011, MAJOR, open.** Carried from TR-002 to TR-011. They cover cases the test plan leaves out: O19 escalated without a case, C10's missing `start` fields and order, C11's single values, an empty or `worktree-handoff` handoff, a stale handoff with no first action, scenarios C4 doesn't contain, markup in a printed `ts` or commit subject, the issue-branch half of O18, a null `next_command`, and the rule that nothing new is stored. Each stands because no case in `test-plan.md` covers it.
- **PR-019, MAJOR, open.** `plan.md` doesn't say which of today's step 7 and 8 rules stay, move, or go, and leaves out two test files that pin that text. It stands because an implementer would have to guess.
- **PR-020, MAJOR, open.** "Issue body is empty" has no definition wfctl can compute, since a GitHub issue with a title and no body reads `ok`. It stands because the route that depends on it can't be implemented as written.
- **PR-021, MAJOR, open.** On a trunk branch the commit window reads `merge-base..HEAD`, which holds only unpushed commits, so a stale handoff there gets an empty window. It stands because the plan has no answer for that case.
- **PR-022, MAJOR, open.** The record says the report ends with the `Start` line, but the contract puts that line above the handoff, where a handoff could carry a forged `Start:` line. It stands because the contract and the record disagree.
- **PR-012 to PR-017, MINOR, open.** Carried from TR-012 to TR-017. They cover notice order, reason codes besides `timeout`, E1's incomplete list of changed cases, P2's stated reason, SC-004 missing from the completion criteria, and table order and a typo.
- **PR-023, MINOR, open.** The window rule doesn't say what an earlier `end` with no digest does, or which branch filter it uses.
- **PR-024, MINOR, open.** The In Flight notice has two kind names across `research.md` and `data-model.md`, and its scope and entry count aren't defined.
- **PR-025, MINOR, open.** FR-007 doesn't say which file "the CLI contract" is, `contracts/cli.md` or `contracts/session-report.md`.

## Review 2026-12-14T13:22Z

- Verdict: unsatisfied
- Reviewed: plan.md a84285bfb356d77aa56cb71838de7ce25eba4aa4, spec.md fe623df086b8af6af157e20b6c93c045efb5f721, .specify/memory/constitution.md absent, design.md 72a568d97b14b5cf68eb426cf51c1781b3298699, research.md 704a69d221f254065003fe9d7c38462333b94096, data-model.md 13d7e1d4fbf38a6d52abe42652e43f8dba8b4d12, quickstart.md aaf6bc68cf3be8b89e86f3638854dc0b814cfcdf, contracts/session-report.md dca6d1d248f23f018cadaa8281c5a9f6c8a05a37, test-plan.md 29afdcef5ea94d714db2476d9af2a96eb0ec3a72, testing-review.md e8083f7a13c1edbf3dc26cb28d606a219fad4bf3, docs/architecture/session-report-names-start-route.md 4992bdc96837e66f11d6705191b2983cf881f8af, docs/architecture/session-briefing-covers-notices.md c4bc211819c9a8001f2928396e8cfbdb72fb5dcb, docs/architecture/session-start-reads-branch-progress.md 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2, plan-review.plan.md a84285bfb356d77aa56cb71838de7ce25eba4aa4 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 14 · MINOR 10 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/434-session-briefing/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-018, PR-024, PR-025) |
| Requirements and traceability | Outstanding (PR-018, PR-024, PR-025) |
| Architecture and boundaries | Outstanding (PR-018, PR-022) |
| Adversarial implementation and verification | Outstanding (PR-019, PR-020, PR-021, PR-023) |
| Testing adequacy | Outstanding (PR-002 to PR-017 and PR-026 open; PR-001 fixed) |
| Security and reliability | Outstanding (PR-008, PR-019, PR-021, PR-022) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by `test-plan.md` O24, C23, and a completion criterion, which bound steps 7 and 8 below 4,424 bytes as SC-001 asks.
- **PR-018, BLOCKER, open.** `plan.md` is unchanged, so the step 8 rewrite still drops the agent's call to ask when the evidence disagrees, which the accepted `session-start-reads-branch-progress` record grants.
- **PR-026, MINOR, open.** Carried from TR-018, and caused by the PR-001 fix. O24's range ends at a `## ` heading the skill doesn't have, so a heading added after step 8 would shorten what C23 measures.
- **PR-002 to PR-017 and PR-019 to PR-025, open.** Unchanged since the earlier review, since none of their inputs changed. Each stands on the evidence the 13:09Z section gives.

## Review 2026-12-14T13:30Z

- Verdict: satisfied
- Reviewed: plan.md 8877bf6931d89ee3fe89f0b9ddd01d4c2c006dfb, spec.md fe623df086b8af6af157e20b6c93c045efb5f721, .specify/memory/constitution.md absent, design.md 72a568d97b14b5cf68eb426cf51c1781b3298699, research.md 704a69d221f254065003fe9d7c38462333b94096, data-model.md 13d7e1d4fbf38a6d52abe42652e43f8dba8b4d12, quickstart.md aaf6bc68cf3be8b89e86f3638854dc0b814cfcdf, contracts/session-report.md dca6d1d248f23f018cadaa8281c5a9f6c8a05a37, test-plan.md 1a938166bcb79da6b01a6c3319a927729974551e, testing-review.md d577ea772b8bf4aa0235339081a8777f2b7a9114, docs/architecture/session-report-names-start-route.md 4992bdc96837e66f11d6705191b2983cf881f8af, docs/architecture/session-briefing-covers-notices.md c4bc211819c9a8001f2928396e8cfbdb72fb5dcb, docs/architecture/session-start-reads-branch-progress.md 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2, plan-review.plan.md a84285bfb356d77aa56cb71838de7ce25eba4aa4 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 14 · MINOR 13 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/434-session-briefing/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-024, PR-025, PR-029) |
| Requirements and traceability | Outstanding (PR-024, PR-025, PR-029) |
| Architecture and boundaries | Outstanding (PR-022) |
| Adversarial implementation and verification | Outstanding (PR-019, PR-020, PR-021, PR-023) |
| Testing adequacy | Outstanding (PR-002 to PR-017 and PR-026 to PR-028 open; PR-001 fixed) |
| Security and reliability | Outstanding (PR-008, PR-019, PR-021, PR-022) |

### Findings

- **PR-018, BLOCKER, fixed.** Fixed by `plan.md § Summary`, which now keeps the agent's call to ask on the `pipeline` route when the evidence disagrees, names the record it comes from, and keeps its test.
- **PR-027, MINOR, open.** Carried from TR-019, and caused by the PR-018 refinement. C24 doesn't say its moved assertion ties the ask to the `pipeline` route.
- **PR-028, MINOR, open.** Carried from TR-020, and caused by the same refinement. C14 still says "the two agent calls".
- **PR-029, MINOR, open.** Caused by the PR-018 fix. FR-008, the narrowing record, and research R6 still give step 8 two calls, while the plan gives three. It stands as MINOR because FR-008 doesn't say the two are the only calls, so a step 8 written to the plan still meets it.
- **PR-002 to PR-017, PR-019 to PR-026, open.** Their inputs are unchanged, apart from PR-019, which also notes that the kept call depends on the `wfctl issue view` clause the plan doesn't keep. Each stands on the evidence in the report.

## Review 2026-12-14T14:53Z

- Verdict: satisfied
- Reviewed: plan.md 22a6288ae6ce43edaf0c219fa3aa65c2ac82f6e7, spec.md adfc855e889d3b33c2abd5f73be142579a33f294, .specify/memory/constitution.md absent, design.md 03af1dcf7ce5b1d14b8d8fdbbd8ebeebe6c98160, research.md 21c91d28d480e03f5a84d3f95b674f8d51d9b7d0, data-model.md 1de35af4abf8d9c32bb9ecf6a81b244ffca85836, quickstart.md e25609458618b184b3472b5e407de3db3c10e6a2, contracts/session-report.md 1a75eb69ce096d713f14a009aed42ee9f7eb1e1c, test-plan.md db34672121be9c88f98759ec33692e5e8e2f14b0, testing-review.md 4e319ea7ce7717ab7ea0e78d34f5a3c6f747e189, docs/architecture/session-report-names-start-route.md 448b2de7b818d215fc5fdfe3864be04219a1c15e, docs/architecture/session-briefing-covers-notices.md c4bc211819c9a8001f2928396e8cfbdb72fb5dcb, docs/architecture/session-start-reads-branch-progress.md 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2, plan-review.plan.md 8877bf6931d89ee3fe89f0b9ddd01d4c2c006dfb (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 15 · MINOR 15 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/434-session-briefing/plan-review.md
- Reason: changed-input

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-024, PR-029, PR-039, PR-040; PR-025 fixed) |
| Requirements and traceability | Outstanding (PR-024, PR-029, PR-039, PR-040; PR-019, PR-020, PR-025 fixed) |
| Architecture and boundaries | Outstanding (PR-029; PR-022 fixed) |
| Adversarial implementation and verification | Outstanding (PR-038; PR-019, PR-020, PR-021, PR-023 fixed) |
| Testing adequacy | Outstanding (PR-003 to PR-013, PR-015 to PR-017, PR-026 to PR-028, PR-030 to PR-037 open; PR-001, PR-002, PR-014 fixed) |
| Security and reliability | Outstanding (PR-008, PR-038; PR-019, PR-021, PR-022 fixed) |

### Findings

- **PR-002, PR-014, MAJOR and MINOR, fixed.** Fixed by the maintainer's answer to E1, recorded under `test-plan.md § Open clarifications`, with O19 planned and C17's new legs.
- **PR-019, PR-020, PR-021, PR-022, PR-023, PR-025, fixed.** Fixed by the maintainer-approved answers now in `spec.md` FR-002, FR-004, FR-007, FR-008, FR-009, `research.md § R3`, `data-model.md`, and the amended `session-report-names-start-route` record.
- **PR-030 to PR-034, MAJOR, open.** Carried from TR-021 to TR-025. They cover the kept and dropped step 7 and 8 rules with no obligation, Story 3 scenarios 2 and 3 with no obligation for the agent's choice, no leg for a stale action that needs new authorization, no empty last-20 leg, and an unbounded trunk window with no start. TR-023 and TR-025 name the maintainer as the one who decides.
- **PR-035 to PR-037, MINOR, open.** Carried from TR-026 to TR-028.
- **PR-038, MAJOR, open.** The window lists commits only, so a stale first action that leaves no commit, such as a push, an issue write, or a review run, reads as not done, and the contract tells the agent to start on it. It stands because FR-004 names commits only, and choosing what else the window reads is the maintainer's.
- **PR-039, MINOR, open.** The printed check-route line says "start on it" without FR-008's authorization condition.
- **PR-040, MINOR, open.** Research R1 keeps its first decision beside the revised one.
- **PR-003 to PR-013, PR-015 to PR-017, PR-024, PR-026 to PR-029, open.** Each stands on the evidence in the report.

## Review 2026-12-14T16:40Z

- Verdict: unsatisfied
- Reviewed: plan.md 6019cd00f9d1cecaf3d00ba4f03e46902d3d9efa, spec.md ae4fcdae7093717cf1a198996c5f21e9c4a92f72, .specify/memory/constitution.md absent, design.md de117bf25670c478280b5f1fb21d5ef093237698, research.md 655adb0aebfe8275ab0250ed6c54447bddde704f, data-model.md 5b61833a9769937a3ab50caf1767d6105a21d49f, quickstart.md 9c38ebe92968938678a840d103da3bb85326e61e, contracts/session-report.md 27f80d5eb887f340b60495ea8c4fba12c5d05c52, test-plan.md 04c4f51f5622c9cb8a2d7c17c88b14a4f5de104a, testing-review.md dc1a44a7792d2a572873c741bf286e2ffd7ac498, docs/architecture/session-report-names-start-route.md 061fa67b7da3f374fd4722bdba38376edf3e62ca, docs/architecture/session-briefing-covers-notices.md c4bc211819c9a8001f2928396e8cfbdb72fb5dcb, docs/architecture/session-start-reads-branch-progress.md 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2, plan-review.plan.md 22a6288ae6ce43edaf0c219fa3aa65c2ac82f6e7 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 13 · MINOR 9 · Fixed since the earlier review: 29
- Detail: /home/pfms/wfctl-specs/434-session-briefing/plan-review.md
- Reason: correction
- From fixes: 8

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-024, PR-054, PR-061) |
| Requirements and traceability | Outstanding (PR-058, PR-062, PR-024; PR-029, PR-038, PR-039, PR-040 fixed) |
| Architecture and boundaries | Outstanding (PR-059, PR-060) |
| Adversarial implementation and verification | Outstanding (PR-058, PR-059) |
| Testing adequacy | Outstanding (PR-041 to PR-057 open; PR-001 to PR-040's TR findings fixed) |
| Security and reliability | Outstanding (PR-041, PR-049, PR-059) |

### Findings

- **PR-041, BLOCKER, open.** Carried from TR-041. FR-015's In Flight write and the `PreCompact` append change the handoff after the stop, so `stale_handoff_since` returns nothing and the check route ends in the case that created it. Decides: maintainer.
- **PR-042 to PR-052, MAJOR, open.** Carried from TR-042 to TR-052: the restarted session takes the handoff route, the capture's question and In Flight shapes, the append's bounds, step 8 text cases for rule 6 and FR-015, the sync, comment, review, sign-off, and push legs, and a comment with no target issue. TR-042, TR-044, TR-050, and TR-051 name the maintainer.
- **PR-058, MAJOR, open.** Opening and merging a PR go through `gh`, which logs nothing, so the PR leg counts on a `change-<verb>` entry real use never writes.
- **PR-059, MAJOR, open.** The compaction hook reprints the session-start `Start` line mid-session, which on the handoff route tells a working agent to quote the first action again.
- **PR-053 to PR-057, MINOR, open.** Carried from TR-053 to TR-057.
- **PR-060, PR-061, PR-062, PR-024, MINOR, open.** No module named for the hook's reader and writer, a stale Order of work item, whose sign-off rule 4 means, and the In Flight notice's scope.
- **PR-003 to PR-013, PR-015 to PR-017, PR-026 to PR-040 (except PR-024), fixed.** Fixed with their TR findings and the corrections to FR-004, FR-008, the record, and R1.

## Sign-off 2026-12-14T17:58Z

- Signed off: plan.md c49a135891983b6083f33f111978b4454c3e6cac
- Reason: Round 5 blocker fixed and tested, hooks moved to #682, remaining findings accepted as test work for implementation
- Reviewed copy: compared

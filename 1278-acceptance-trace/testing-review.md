# Testing review: Trace agreed criteria into the test plan and flag stale walkthroughs

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | aa68ecd2480883f491a920236c8d4b02c26264f3 | test plan |
| design.md | 9a110a96037009b9194a0ab2a22cec0262409ead | design |
| spec.md | 2f41d04c5bb9409154d6284bfe2e8fe755a13c54 | requirements |
| plan.md | 0f5366aab78fd4fde251b4ad38f26d16cf100f05 | plan |
| research.md | 4c63a11a588467db78741f97a7a10eb1da5cd87d | research |
| data-model.md | 124ff1c06e4c3dfd46df3416836c5c56dfa470e9 | data model |
| quickstart.md | 5471bac0a929f118f997ae28bb9bd377a675fda0 | quickstart |
| contracts/cli.md | 773b0f0ea2c7b05cd887f82fd53565a134fc1651 | contract |
| agreed-scope.md | aa2dbca45c7a799bc861fb1a81b7ce6d52c8ee1f | agreed scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/plan-covers-agreed-criteria.md | 8526d622d77c8c015361b255eb976eee0d66fc52 | level-2 record |
| docs/architecture/walkthrough-evidence-goes-stale.md | 5da2fe3337d4f3168ab226b7f92288de2775865b | level-2 record |
| docs/architecture/design/1278-coverage-prints-with-scope-check.md | 7d8b19d3318679dfde30c00cd26ddce492e9c74c | level-3 record |
| docs/architecture/agreed-scope-kept-with-specs.md | 9cb84af7745b5e52e818fe8c8731360fea81a263 | level-2 record |

Every identity in the plan's `Inputs` table matches the file on disk. Since the last review, the maintainer amended issue 1278, so the agreed scope now has five criteria, AC1 to AC5.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of ebfb90c55f6779a32340d5942c7cea694c096d64
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O8, FR-008
- Evidence: test-plan.md § Obligations O8 covered only "with no such heading the check prints `ℹ … lists no acceptance criteria`". spec.md FR-008 also says "With no agreed scope saved, coverage MUST print nothing of its own".
- Why it matters: code that printed a coverage line with no scope saved passed every planned case.
- Response: fixed by test-plan.md O28 (FR-008) and C27, which asserts no coverage line from `wfctl scope check` and no `acceptance-coverage` problem from `run_checks` with no `agreed-scope.md`.

### TR-002 · BLOCKER · fixed

- About: O26, C25
- Evidence: test-plan.md § Cases C25 reused a guard test that never loads `_pre_open.py`, so it couldn't show O26.
- Why it matters: a top-level `_coverage` or `rich` import in `_pre_open.py` passed the reused test.
- Response: fixed. C25 is withdrawn with its reason, and the new C28 imports `wfctl.evidence._pre_open` in a subprocess and asserts `_coverage`, `_walkthrough`, `_scope`, `typer`, and `rich` are absent from `sys.modules`. O26 now lists C28.

### TR-003 · MAJOR · fixed

- About: O25, O10, FR-010, P4
- Evidence: test-plan.md § Obligations O25 and C10 showed the pre-open problems for two of the five coverage states, and no case compared pre-open's lines with the scope check's.
- Why it matters: a wrapper that dropped or mis-kinded a problem passed at the `_coverage` level.
- Response: fixed. C10 now asserts the kind and subject for an uncovered criterion, an unknown number, an earlier-scope plan, a missing plan, and an escalated-only criterion, and that each problem's lines equal `coverage_lines` for the same plan.

### TR-004 · MAJOR · fixed

- About: O11, FR-011
- Evidence: test-plan.md § Cases C11 showed a single later commit, so the two-commit limit and the count were unshown.
- Why it matters: an off-by-one in the listing or the `…and <n> more` text passed.
- Response: fixed. C11 now makes three later code commits and asserts the count 3, the two newest listed, and `…and 1 more`. The narrower gap, the cases with one or two later commits, is TR-013.

### TR-005 · MAJOR · fixed

- About: P1, FR-011, FR-013
- Evidence: test-plan.md § Failure families P1 named only the criteria reader and the `Source` match; no case covered alternate `ran at` forms or a row naming both `passes at` and `ran at`.
- Why it matters: a reader that missed `` `ran at 1a2b3c4` `` read a stale walkthrough as having no commit.
- Response: fixed by O29 and C29, which cover a backticked id, an uppercase id, a row naming both forms, and `ran at HEAD`. The 7 - 40 length boundary is the narrower gap in TR-014.

### TR-006 · MAJOR · fixed

- About: P2, P10, stale-walkthrough
- Evidence: test-plan.md § Failure families gave the stale check no case for a missing plan, a missing `Case evidence` table, or a short row.
- Why it matters: pre-open runs on every change, mostly before any walkthrough, so a crash there breaks the step.
- Response: fixed by O30 and C30, sourced to plan.md Implementation outline 1 (a short row is left out), with P2 and P10 now naming C30.

### TR-007 · MAJOR · fixed

- About: O10, FR-004
- Evidence: test-plan.md § Obligations O10 said the exit code stays the scope's in every coverage state, and only C1 and C7 showed it, at scope exit 0.
- Why it matters: an override on a scope exit of 1 or 2 would hide there.
- Response: fixed in part by C31, which runs the uncovered state at scope exits 1 and 2 and asserts the coverage lines print both times. The other states are the narrower gap in TR-015.

### TR-008 · MINOR · open

- About: O6, SC-003
- Evidence: test-plan.md § Obligations O6 covers the scope check's one line. spec.md SC-003 and Story 3 scenario 2 also say pre-open "reports no problems for either check" on a covered plan with current walkthroughs. Only C20, a walkthrough, shows it, and C10 shows only the problem states.
- Why it matters: a clean pre-open pass has no automated case, so a regression there waits for the maintainer.
- Response: add one integration case in tests/test_pre_open.py for a covered plan with a current `ran at` row, asserting both checks pass and record no problem.

### TR-009 · MINOR · fixed

- About: C10, O25
- Evidence: test-plan.md § Cases C10's `Shows` cell omitted O25.
- Why it matters: a reader tracing O25 from C10 found nothing.
- Response: fixed. C10's `Shows` now reads `O3, O7, O10, O25`.

### TR-010 · MINOR · open

- About: FR-012, Clarifications 2026-12-18
- Evidence: test-plan.md § Obligations O14 and O24 show the out-of-history and unresolvable commit. spec.md Clarifications say uncommitted edits aren't counted, and FR-012 says "The check compares committed code only". No case shows a dirty tree leaving a current row current.
- Why it matters: a check that counted the working tree would flag a row stale on every dirty run.
- Response: add a case with an uncommitted code edit after a current row and assert the row stays current.

### TR-011 · MINOR · open

- About: O3, AC3
- Evidence: test-plan.md § Obligations O3 is the only row naming AC3, which agreed-scope.md words as "Have the agent complete available checks within its authority and identify exactly what remains when blocked. Keep unresolved requirements visible even when CI passes or a follow-up exists." O3 shows only the `⚠ … waits on the maintainer` line and the pre-open `person` problem, and the plan doesn't say how this delivers the rest of AC3. The amendment renumbered this criterion from AC4.
- Why it matters: the coverage check reads AC3 as covered because O3 names it, though O3 shows one part of it.
- Response: say in the plan which part of AC3 O3 delivers and what covers the rest, or name AC3 in an obligation that shows the rest.

### TR-012 · MINOR · open

- About: O1 to O9, C2 to C9, C26, test levels
- Evidence: test-plan.md § Obligations gives O1 to O9 the level `unit` and outcomes that are printed lines of `wfctl scope check`. § Cases says only C1, C7, and C31 run the command, and C2 to C6, C8, C9, and C26 say "reads as" or "prints" without naming whether they call `_coverage` or the command.
- Why it matters: wiring in `wfctl/cli.py` that drops a state's lines passes the cases that call `_coverage` directly.
- Response: say in each case whether it runs the command or the module, with the lines asserted from the command for at least one case per state.

### TR-013 · MINOR · open

- About: O11, FR-011
- Evidence: test-plan.md § Cases C11 now shows three later commits. The earlier single-commit case is gone, and no case shows one or two later commits. contracts/cli.md lists up to two and gives `…and <n> more` only for the rest.
- Why it matters: code that prints `…and 0 more`, or a `…and` line at exactly two commits, passes C11.
- Response: add rows to C11, or a case, for one and for exactly two later commits, asserting no `…and` line and the count in the header.

### TR-014 · MINOR · open

- About: O29, C29, plan.md Assumptions
- Evidence: test-plan.md § Assumptions says "A `ran at` commit id is 7 - 40 hex characters", and O29 gives the outcome for a word that isn't one. C29 shows only `HEAD` as the non-hex value.
- Why it matters: an off-by-one at the length limits, such as accepting six characters or rejecting forty, passes C29.
- Response: add a six-character hex id and a 41-character one to C29, and a full 40-character id as the accepted limit.

### TR-015 · MAJOR · fixed

- About: O10, FR-004, C31
- Evidence: test-plan.md § Obligations O10 says "The exit code of `wfctl scope check` stays the scope's in every coverage state". C1 shows uncovered at exit 0, C31 uncovered at exits 1 and 2, and C7 no plan. No case shows the waiting, unknown-number, earlier-scope, covered, or no-criteria states with their exit codes.
- Why it matters: wiring that exits non-zero for a `⚠` line, such as the waiting or earlier-scope state, passes every planned case, and a `⚠` is the likeliest to be treated as a failure.
- Response: fixed by C32, which runs every coverage state in contracts/cli.md with the scope matching and asserts exit 0. C31 shows exits 1 and 2. What C32 asserts beyond the exit code is the narrower gap in TR-016.

### TR-016 · MAJOR · open

- About: C32, O10
- Evidence: test-plan.md § Cases C32 runs each coverage state, "asserting `wfctl scope check` exits 0 in each", and marks `Fails before` as `yes`. With a matching scope, the command already exits 0 without the coverage check, so an exit-code assertion passes before the code exists. testing-policy.md asks each new behavioral case to fail first.
- Why it matters: a fixture that never reaches the waiting or earlier-scope state passes too, so C32 doesn't show that the state leaves the exit code alone.
- Response: have C32 also assert each state's line from contracts/cli.md.

### TR-017 · MINOR · open

- About: Escalations E1, Completion criteria
- Evidence: test-plan.md § Escalations E1 still reads "the coverage check reports AC3 as waiting on the maintainer, and the PR body names both", and § Completion criteria still allows the PR body to name E1 as waiting. The maintainer has since amended the issue, plan.md says E1 was answered, and AC3 now names a different criterion.
- Why it matters: an agent writing the PR body from the plan could report the wrong criterion as waiting on the maintainer.
- Response: replace E1 with "None", and drop the completion criterion for it.

## Disagreements

TR-015 asked for scope exits 0, 1, and 2 on every coverage state. C31 and C32 vary the state and the scope exit separately, and I read that as enough for O10.

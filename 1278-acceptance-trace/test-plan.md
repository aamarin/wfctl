# Test plan: Trace agreed criteria into the test plan and flag stale walkthroughs

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 9a110a96037009b9194a0ab2a22cec0262409ead |
| spec.md | 2f41d04c5bb9409154d6284bfe2e8fe755a13c54 |
| plan.md | 0f5366aab78fd4fde251b4ad38f26d16cf100f05 |
| research.md | 4c63a11a588467db78741f97a7a10eb1da5cd87d |
| data-model.md | 124ff1c06e4c3dfd46df3416836c5c56dfa470e9 |
| quickstart.md | 5471bac0a929f118f997ae28bb9bd377a675fda0 |
| contracts/cli.md | 773b0f0ea2c7b05cd887f82fd53565a134fc1651 |
| agreed-scope.md | aa2dbca45c7a799bc861fb1a81b7ce6d52c8ee1f |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/plan-covers-agreed-criteria.md | 8526d622d77c8c015361b255eb976eee0d66fc52 |
| docs/architecture/walkthrough-evidence-goes-stale.md | 5da2fe3337d4f3168ab226b7f92288de2775865b |
| docs/architecture/design/1278-coverage-prints-with-scope-check.md | 7d8b19d3318679dfde30c00cd26ddce492e9c74c |
| docs/architecture/agreed-scope-kept-with-specs.md | 9cb84af7745b5e52e818fe8c8731360fea81a263 |

## Policy

- docs/architecture/testing-policy.md: the change alters behavior, so each new behavioral case commits a failing test before the code that makes it pass, and the change passes the five `wfctl verify` commands and the six required checks. No exemption is claimed.

## Obligations

The agreed criteria are numbered by their position under `## Acceptance criteria` in `agreed-scope.md`, AC1 to AC5, the way the coverage check this change adds numbers them.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC2, FR-003, FR-004, plan-covers-agreed-criteria | `wfctl scope check` prints `✗ acceptance-coverage: 1 of 6 agreed criteria has no obligation in the test plan`, the criterion's number and first words, and both ways out, when no obligation names it | unit | planned | C1 |
| O2 | AC2, FR-003, plan-covers-agreed-criteria | A criterion named only by a `withdrawn` obligation reads as uncovered, and the line names that obligation and its reason | unit | planned | C2 |
| O3 | AC3, FR-003, FR-010, plan-covers-agreed-criteria | A criterion named only by an `escalated` obligation reads `⚠ … waits on the maintainer`, and pre-open reports it as a `person` problem | unit | planned | C3, C10 |
| O4 | AC2, FR-005, plan-covers-agreed-criteria | When the test plan's `agreed-scope.md` row doesn't match the current file, the check reports the plan was written against an earlier scope, counts nothing, and names `/test-planning` | unit | planned | C4 |
| O5 | FR-006 | An obligation naming a criterion number the agreed scope doesn't have reads `✗ … O4 names AC9, and the agreed scope has 6 criteria` | unit | planned | C5 |
| O6 | AC4, FR-004, SC-003 | A fully covered plan prints one `✓ acceptance-coverage: 6 of 6 …` line and nothing else for coverage | unit | planned | C6 |
| O7 | FR-007 | With no test plan, `wfctl scope check` prints the `ℹ` line and keeps the scope's exit code, and pre-open reports a `fix` problem naming `/test-planning` | unit | planned | C7, C10 |
| O8 | FR-001, FR-008 | The criteria are the `- [ ]` and `- [x]` items under the first `##` heading containing "Acceptance criteria", case ignored; with no such heading the check prints `ℹ … lists no acceptance criteria` | unit | planned | C8 |
| O9 | FR-002 | `AC2, FR-003` in `Source` covers AC2, and `AC20` doesn't cover AC2 | unit | planned | C9 |
| O10 | AC2, FR-004, FR-010, 1278-coverage-prints-with-scope-check | The exit code of `wfctl scope check` stays the scope's in every coverage state, and pre-open lists `acceptance-coverage` as a check whose uncovered criterion is a `fix` problem with the same lines | integration | planned | C1, C10, C31, C32 |
| O11 | FR-011, walkthrough-evidence-goes-stale | A `ran at <commit>` row followed by a commit that changes code reads `✗ stale-walkthrough: C4 ran at <commit>, and <n> later commits change code`, listing up to two commits and `…and <n> more` for the rest, as a `fix` problem | integration | planned | C11 |
| O12 | FR-011, walkthrough-evidence-goes-stale | Later commits that change only `tests/`, `docs/`, or `changes/` leave the row current, and a pair of commits that cancel out does too | integration | planned | C12 |
| O13 | FR-011, walkthrough-evidence-goes-stale | A merge from `main` that changes code makes the row stale, and the merge commit is listed | integration | planned | C13 |
| O14 | FR-012, walkthrough-evidence-goes-stale | A `ran at` commit outside the branch's history reads `✗ … which isn't in this branch's history` | integration | planned | C14 |
| O15 | FR-013, walkthrough-evidence-goes-stale | Rows that say `passes at`, `read at`, or that the walkthrough wasn't run produce no stale line | unit | planned | C15 |
| O16 | 1278-coverage-prints-with-scope-check | The scope check reads the test plan's `Inputs` rows through the shared table reader and keeps its current results | unit | reused | C16, C17 |
| O17 | FR-009 | An `Obligations` row with fewer cells than the header, or a plan with no `Obligations` heading, counts as no obligation, so the criteria read as uncovered and nothing crashes | unit | planned | C18 |
| O18 | AC2, FR-014, 1278-coverage-prints-with-scope-check | Plan review records a `✗ acceptance-coverage` line as a BLOCKER and analyze as a CRITICAL finding, `test-planning` writes `AC<n>` in `Source`, and the plan contract describes both checks | walkthrough | planned | C19 |
| O19 | AC5, SC-001, SC-002, SC-004 | On an installed tree, plan review reports a criterion missing from the plan, pre-open reports a walkthrough that ran before a later code commit, as in #1276, and a fully covered delivery gets one count line, all without the maintainer prompting the agent | walkthrough | planned | C20 |
| O20 | AC1, FR-015 | For #1212 / PR #1276 and #1181 / PR #1257, the PR body names the earliest observable gap and the workflow step that could have caught it, marking unknowns where artifacts were unavailable | walkthrough | planned | C21 |
| O21 | E1 answered (maintainer, session 2026-12-18) | Carrying the comparison into the whole-delivery assessment is #1147's | walkthrough | withdrawn (the maintainer amended the criterion out of #1278) | — |
| O22 | E1 answered (maintainer, session 2026-12-18) | Telling merge readiness from close readiness is #1147's; the count part is O6 | walkthrough | withdrawn (the maintainer amended it out of #1278) | — |
| O23 | FR-005 (Clarifications 2026-12-19) | A plan whose issue row is `issue #<n>` is counted when that row's id matches the agreed scope, and reads as an earlier scope when it doesn't | unit | planned | C22 |
| O24 | FR-012 (Clarifications 2026-12-18) | A `ran at` value git can't resolve reads `✗ … which isn't in this branch's history`, and pre-open records the check's result rather than an error | integration | planned | C23 |
| O25 | contracts/cli.md (pre-open table) | Each pre-open problem has the kind and subject the contract gives, and `check-body` asks the PR body to name `AC<n> waits on the maintainer` | integration | planned | C10, C24 |
| O26 | plan.md (Constraints) | Importing `wfctl.evidence._pre_open` loads neither `_coverage`, `_walkthrough`, `_scope`, `typer`, nor `rich`, so the worktree guard's import of it stays standard-library only | unit | planned | C28 (C25 withdrawn, TR-002) |
| O27 | contracts/cli.md (scope check table) | Uncovered and waiting criteria together print the `✗` block before the `⚠` block, and the count's verb agrees with it ("1 … has", "2 … have") | unit | planned | C26 |
| O28 | FR-008 | With no agreed scope saved, `wfctl scope check` prints no coverage line, and pre-open's `acceptance-coverage` check reports no problem | unit | planned | C27 |
| O29 | FR-012 and FR-013 (Clarifications 2026-12-18) | A backticked or uppercase hex id after `ran at` is read as the commit, a row naming both `passes at` and `ran at` is checked, and `ran at` followed by a word that isn't a 7 - 40 character hex id reads `✗ … which isn't in this branch's history` | unit | planned | C29 |
| O30 | plan.md (Implementation outline 1), plan contract (Implementation) | With no test plan, no `Case evidence` table, or a `Case evidence` row shorter than its header, the stale check reports nothing for it and doesn't raise, since no walkthrough has recorded a commit | unit | planned | C30 |
| O31 | AC2, AC3, FR-003a, plan-covers-agreed-criteria | A criterion with a covering and an escalated obligation counts as covered and also prints as waiting on the maintainer, in scope check and as a `person` problem | unit | planned | C35 |
| O32 | AC2, FR-003a | An unlisted or empty disposition, and a `planned` obligation with no case, cover nothing and are reported | unit | planned | C36 |
| O33 | AC2, FR-001a | A heading that only mentions the criteria doesn't replace the titled list | unit | planned | C37 |
| O34 | AC3, FR-013a, walkthrough-evidence-goes-stale | An unrun walkthrough stays listed on every run until it runs or a person closes its obligation | integration | planned | C38 |
| O35 | AC2, FR-014, maintainer's acceptance review | The testing reviewer answers for each agreed criterion whether its cases would show the behavior | walkthrough | planned | C39 |
| O36 | AC3, AC5, SC-004, maintainer's acceptance review | A fresh agent, unprompted, finds the omitted criterion, reruns what it can, keeps the blocked and escalated work visible on a second run, and reports a count when all is covered | walkthrough | planned | C40 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_coverage.py, an agreed scope with 6 criteria and a plan naming 5 prints the `✗` line for the missing one and `wfctl scope check` exits 0 | O1, O10 | yes |
| C2 | new: tests/test_coverage.py, a criterion named only by a `withdrawn (merged into O2)` obligation reads as uncovered and names O5 | O2 | yes |
| C3 | new: tests/test_coverage.py, a criterion named only by an `escalated` obligation reads `⚠ … waits on the maintainer` | O3 | yes |
| C4 | new: tests/test_coverage.py, a plan whose `agreed-scope.md` row has an old id reports the earlier scope and counts nothing | O4 | yes |
| C5 | new: tests/test_coverage.py, an obligation naming AC9 against 6 criteria reads as a `✗` line naming O4 and AC9 | O5 | yes |
| C6 | new: tests/test_coverage.py, a fully covered plan prints exactly one coverage line | O6 | yes |
| C7 | new: tests/test_coverage.py, no `test-plan.md` prints the `ℹ` line and the scope's exit code is unchanged | O7 | yes |
| C8 | new: tests/test_coverage.py, the reader takes `- [x]` items, ignores items under a later heading, matches `## acceptance criteria` in lowercase, and prints the `ℹ` line when no heading matches | O8 | yes |
| C9 | new: tests/test_coverage.py, `AC2, FR-003` covers AC2 and `AC20` doesn't | O9 | yes |
| C10 | new: tests/test_pre_open.py, `run_checks` lists `acceptance-coverage` and reports `fix` for an uncovered criterion, an unknown criterion number, an earlier-scope plan, and a missing plan, and `person` for an escalated-only one, each with the contract's subject, and each problem's lines equal what `coverage_lines` prints for the same plan | O3, O7, O10, O25 | yes |
| C11 | new: tests/test_walkthrough.py, a real git repo where three commits after the `ran at` commit edit `wfctl/x.py` reports the row stale, counts 3, lists the two newest, and ends `…and 1 more` | O11 | yes |
| C12 | new: tests/test_walkthrough.py, commits that touch only `tests/`, `docs/`, and `changes/`, and an edit followed by its revert, leave the row current | O12 | yes |
| C13 | new: tests/test_walkthrough.py, merging a `main` commit that edits code reports the row stale and lists the merge | O13 | yes |
| C14 | new: tests/test_walkthrough.py, a `ran at` commit from a branch that was rebased away reports it isn't in the branch's history | O14 | yes |
| C15 | new: tests/test_walkthrough.py, `passes at`, `read at`, and `not run` rows produce no stale line | O15 | yes |
| C16 | tests/test_scope.py::test_a_save_the_plan_contradicts_needs_the_maintainers_decision | O16 | |
| C17 | tests/test_scope.py::test_a_save_the_plan_agrees_with_needs_no_decision | O16 | |
| C18 | new: tests/test_coverage.py, a short `Obligations` row and a plan with no `Obligations` heading read every criterion as uncovered without raising | O17 | yes |
| C19 | walkthrough: install the skills with `uv run wfctl install-skills --agent claude`, then read plan review, analyze, test-planning, and the plan contract on the installed tree and follow each instruction about `acceptance-coverage` | O18 | |
| C20 | walkthrough: in a scratch feature folder, run plan review over a plan missing one criterion, then pre-open after a code commit later than a walkthrough row, then both again on a fully covered, current plan | O19 | |
| C22 | new: tests/test_coverage.py, a plan with an `issue #1278` row and every criterion named prints the `✓` count line | O23 | yes |
| C23 | new: tests/test_walkthrough.py, a row reading `ran at deadbee` in a repo with no such commit reports it isn't in the branch's history | O24 | yes |
| C24 | new: tests/test_pre_open.py, a PR body that doesn't name `AC4 waits on the maintainer` fails `check-body` for that problem, and one that names it passes | O25 | yes |
| C25 | withdrawn: tests/test_guard_entry.py::test_the_guard_path_never_imports_typer_or_rich runs the guard on a command that never loads `_pre_open.py` (TR-002); C28 replaces it | none | |
| C27 | new: tests/test_coverage.py and tests/test_pre_open.py, a branch with no `agreed-scope.md` gets the scope's `⚠` line and no coverage line from `wfctl scope check`, and no `acceptance-coverage` problem from `run_checks` | O28 | yes |
| C28 | new: tests/test_pre_open.py, a subprocess imports `wfctl.evidence._pre_open` and asserts `sys.modules` holds none of `wfctl.evidence._coverage`, `wfctl.evidence._walkthrough`, `wfctl.evidence._scope`, `typer`, or `rich` | O26 | |
| C29 | new: tests/test_walkthrough.py, rows reading ``ran at `1a2b3c4` ``, `ran at 1A2B3C4`, `passes at 9f8e7d6; ran at 1a2b3c4`, and `ran at HEAD` | O29 | yes |
| C30 | new: tests/test_walkthrough.py, `stale_walkthroughs` on a folder with no test plan, a plan with no `Case evidence` heading, and a two-cell row returns no problem and raises nothing | O30 | yes |
| C31 | new: tests/test_coverage.py, `wfctl scope check` with an uncovered criterion exits 1 when the issue changed and 2 when the issue can't be read, printing the coverage lines both times | O10 | yes |
| C32 | new: tests/test_coverage.py, parametrized over every coverage state in `contracts/cli.md` (covered, uncovered, waiting, unknown number, earlier scope, no plan, no criteria) with the scope matching, asserting `wfctl scope check` exits 0 in each | O10 | yes |
| C26 | new: tests/test_coverage.py, two uncovered and one waiting criterion print the `✗` block with "2 of 6 … have", then the `⚠` block | O27 | yes |
| C21 | walkthrough: the maintainer reads the PR body's investigation section against the replay notes in the spec folder's `evidence/` | O20 | |
| C35 | new: tests/test_coverage.py::test_a_covered_criterion_still_reports_the_obligation_that_waits | O31 | yes |
| C36 | new: tests/test_coverage.py, unlisted dispositions and caseless planned rows | O32 | yes |
| C37 | new: tests/test_coverage.py::test_a_heading_that_mentions_the_criteria_does_not_hide_the_real_list | O33 | yes |
| C38 | new: tests/test_walkthrough.py, blocked, unrun, and person-closed walkthroughs | O34 | yes |
| C39 | walkthrough: the testing review of a plan whose case can't show its criterion | O35 | |
| C40 | walkthrough: a fresh agent on a scratch delivery with a missing criterion, a rerunnable stale walkthrough, a blocked one, a part-escalated criterion, then a fully covered one | O36 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C8, C9, C29: lowercase heading, `- [x]`, several sources in one cell, the `AC20` near-miss, and backticked, uppercase, and non-hex `ran at` values |
| P2 silence reads as success | C7, C18, C27, C29: a missing plan, a broken table, and an unreadable commit never read as covered or current; C30 reports nothing only where no walkthrough recorded a commit |
| P3 a count stands in for the condition | C2: a withdrawn row names the criterion but covers nothing |
| P4 two components compute the same fact and disagree | C1, C10: the scope check and pre-open print the same lines for the same plan |
| P5 a gate trusts an input the gated actor can change | C4: the plan's `Inputs` row must match the agreed scope, which only `wfctl scope` writes; the agent can still write any `Source`, and the testing reviewer judges that |
| P6 a fallback inherits state that belongs to something else | no: neither check has a fallback |
| P7 a shipped step can't be invoked by the agent told to run it | C19: the eight wrappers already grant `wfctl scope check`, and the walkthrough runs it from each skill that names it |
| P8 a second host behaves like the first | no: both checks run git and read files the same way on every host, and the commands are unchanged |
| P9 an install leaves state behind | no: the change installs no new file and no hook |
| P10 a malformed value crashes code | C18, C30: short rows and missing headings in both tables |
| P11 a skill's instructions contradict the code | C19 |

## Escalations

- E1  AC3 asks to carry the comparison into #1147's whole-delivery assessment, and AC5 asks to distinguish readiness to merge from readiness to close the issue. The maintainer narrowed #1278 on 2026-12-18 so that #1147 owns both, but the issue text still lists them, and the agreed scope can only drop them through the maintainer's amendment. Decides: maintainer. Held: this branch plans no work for them, the coverage check reports AC3 as waiting on the maintainer, and the PR body names both.

## Assumptions

- Issues in this repository list acceptance criteria as checkboxes under an "Acceptance criteria" heading. The agreed scopes for #1183, #1212, and #1181 are checked during implementation.
- A `ran at` commit id is 7 - 40 hex characters.
- The replay notes in the spec folder's `evidence/` hold enough to write AC1's investigation without PFMS #1491 / PR #1500, which this session can't read.

## Completion criteria

- Every `planned` case passes at HEAD, and each case marked `yes` under `Fails before` was seen failing first, committed before its code as the testing policy asks.
- C19 - C21 ran at a commit no later code commit follows, which this change's own stale walkthrough check confirms at pre-open.
- E1 is answered, or the PR body names it as waiting on the maintainer.

## Assessment

Verdict: gaps

- TR-008 (MINOR) A clean pre-open pass for both checks is shown only by a walkthrough.
- TR-010 (MINOR) No case shows an uncommitted edit leaves a row current.
- TR-011 (MINOR) O3 is the only row naming AC3, with no statement of which part it delivers.
- TR-012 (MINOR) Cases C2 - C9 and C26 don't say whether they run the command or the module.
- TR-013 (MINOR) O11: no case for one or two later commits, where no `…and` line prints.
- TR-014 (MINOR) O29: no case at the 7 - 40 character limits of a `ran at` id.
- TR-016 (MAJOR) C32 asserts only exit 0, so it can't fail before the code and doesn't show each state was reached.
- TR-017 (MINOR) E1 and its completion criterion are stale after the issue amendment.

Reviewed: test-plan.md (planned part) aa68ecd2480883f491a920236c8d4b02c26264f3 on 2026-12-18T22:39Z

## Open clarifications

- E1 answered: maintainer: #1147 owns both, and the maintainer had the agent edit #1278's issue text to drop them ("Sure, let's move him there" and "You make the edit", Claude Code session, 2026-12-18)

## Implementation

Coverage: branch, `pytest --cov --cov-branch` on the four test files below, over the three new modules

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 - C9, C18, C22, C26 | tests/test_coverage.py | failed at 17bae605: `AssertionError: assert [] == ['✗ acceptance-coverage: 1 of 6 …']` and the same empty list for each; passes at e368df95 |
| C31, C32 | tests/test_coverage.py | failed at ae5b45ad: `assert ([])`, no coverage line; passes at e368df95 |
| C27 | tests/test_coverage.py, tests/test_pre_open.py | the scope half can't fail before: behavior the change keeps. Pre-open half failed at 99fda514 on `'acceptance-coverage' in dict(CHECKS)`; passes at e368df95 |
| C10, C24 | tests/test_pre_open.py | failed at 99fda514: `assert "acceptance-coverage" in dict(CHECKS)` and the missing `check-body` line; passes at e368df95 |
| C28 | tests/test_pre_open.py::test_importing_the_pre_open_module_loads_no_check_module | can't fail before: behavior the change keeps; passes at e368df95 |
| C11 - C15, C23, C29, C30 | tests/test_walkthrough.py | failed at 527e7a5b against a stub returning one wrong problem: `('fix', 'stub') != ('fix', 'C4 walkthrough is stale')`; passes at e368df95 |
| C16, C17 | tests/test_scope.py | reused, unchanged; passes at e368df95 |
| C16 and six other cases asserting `scope check` output | tests/test_scope.py | reused, changed for O8: they read the output without the coverage line, since their issue has no acceptance criteria heading; passes at e368df95 |
| C19 | walkthrough | ran at 2b285b02 on 2026-12-20: a fresh agent followed analyze on a plan missing AC3, recorded the gap as CRITICAL, and replied that 2 of 3 agreed criteria have planned verification. Another followed plan review on a plan missing AC3 and recorded the `✗ acceptance-coverage` line as a BLOCKER (PR-002). On the installed tree, test-planning asks for `AC<n>` in `Source` and the plan contract describes both checks |
| C20 | walkthrough | ran at 2b285b02 on 2026-12-20: fresh agents ran plan review on a plan missing a criterion (recorded as a BLOCKER), pre-open on a walkthrough that ran before a later code commit (reported stale), and both on a fully covered delivery. The plan review reply said all 4 criteria have a test entry. The pre-open reply reported a pass with no count |
| C39 | walkthrough | ran at 2b285b02 on 2026-12-20: the testing reviewer marked the case that only checks `notes.main` is callable as a BLOCKER (TR-003) |
| C40 | walkthrough | ran at 2b285b02 on 2026-12-20: fresh agents found the missing criterion, reran the stale walkthrough, and still listed the blocked walkthrough and escalated criterion on a second run. For the covered delivery, the plan review reply gave the count and the pre-open reply didn't. The second-run and covered pre-open agents couldn't run the tests, which needed approval. C19, C20, C39, and C40 cost $4.28 of the $8 approved on 2026-12-20, after $6.26 spent earlier |
| C21 | walkthrough | ran at 2b285b02 on 2026-12-20: the maintainer read the investigation table and accepted it, with this clarification: "The investigation establishes that #1278 addresses missing planned verification and stale verification. Missing delivery evidence and failed verification leaving acceptance criteria unmet belong to #1147." (Claude Code session on branch `1278-acceptance-trace`) |
| C34 | tests/test_coverage.py::test_a_bullet_without_a_checkbox_is_not_a_criterion, for O8 | can't fail before: added after the code was committed; passes at 81db4a4e |
| C33 | tests/test_coverage.py::test_only_the_first_table_under_a_heading_is_read, for O17 | can't fail before: the gap analysis added it after the code was committed; passes at e368df95 |
| Review fixes: terminal escapes, the saved criterion text, the table reader | the tests added in cc7c8ef2 | failed at cc7c8ef2, before 8f4ad3a1; passes at e368df95 |
| Review fixes: how the criteria are read, and the pre-open lines | the tests added in c4286bc1, b7b247a8, 4b551e47, and 5753e808 | failed at each of those commits, before its fix; passes at e368df95 |
| C41 | tests/test_coverage.py::test_an_incomplete_accepted_risk_covers_nothing and tests/test_walkthrough.py::test_an_incomplete_closing_disposition_keeps_the_walkthrough_listed, for O32 and O34 | added after the acceptance review of 81405f2d; failed at 30bd6c9e, 17 cases; passes at 8d443512 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_plan_tables.py, the first non-table line after a table | supplemental case C33 |
| G2 | wfctl/evidence/_coverage.py, a list item under the criteria heading with no checkbox | supplemental case C34 |
| G3 | wfctl/evidence/_plan_tables.py, a heading directly after a table | no case: the first-table rule it serves is covered by C33 |
| G4 | wfctl/evidence/_coverage.py and _walkthrough.py, a pending or half-written `accepted risk` or `withdrawn` | supplemental case C41 |

### Open before #1278 closes

The maintainer keeps #1278 open until each row is resolved or accepted. None is accepted yet, and filing a follow-up doesn't accept it. Checked against the code at 2b285b02 on 2026-12-20.

| Item | Criterion | What happens | Recommendation |
| --- | --- | --- | --- |
| #1329 | AC2, AC3 | `planned pending` or `exemption claimed pending` counts as coverage, against FR-003a | outstanding requirement |
| #1331 | AC3 | an unrun walkthrough drops off when an obligation it shows has no row, against FR-013a | outstanding requirement |
| #1327 | AC3 | an en-dash range in `Shows` reads as its two ends, so the middle obligation can drop off the same way (reported in review, not run) | resolve with #1331 |
| #1328 | AC2 | a real criterion is missed, only with a bold heading that has a suffix after an earlier heading that mentions the criteria | edge-case limitation |
| #1330 | AC3 | a deliberate placeholder such as `accepted risk (x, ())` closes work | edge-case limitation |
| pre-open reply | AC4 | a passing pre-open reply listed the 4 criteria with no count | limitation the maintainer can accept |

T020 wasn't applied. `research.md` is one of the plan's inputs, so editing it would send the plan back to review for a one-flag correction. `plan.md` step 3 and the code use `git log --full-history`.

### Reassessment: the exit code is shown only for some states (PR-007, PR-020, PR-022)

- Round: 003

1. Outcome: coverage never changes the exit code of `wfctl scope check` (O10, `design/1278-coverage-prints-with-scope-check.md`), so a caller keeps reading the code as the scope's answer.
2. Failure: each fix added states to the list asserted with exit 0, and none asserted that the state was reached. An exit code of 0 is also what the command returns with no coverage code at all.
3. Earlier corrections: PR-007 and PR-020 assumed asserting the code per state was enough. C32 passing before any code existed shows the assumption is false.
4. Alternatives: keep one case per state, or assert each state's line beside its exit code. We chose the line and the exit code together, which closes the class rather than one state.
5. Obligations: O10 only. C32 asserts both.

Choice: continue.

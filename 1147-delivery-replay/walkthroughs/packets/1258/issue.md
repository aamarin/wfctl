## Goal

Someone can say, from live runs, that plan review does what #1195 wrote, and the small gaps its reviews left are closed.

## Context

#1195 merged on 2026-12-15 at d17052f3. It gives every open BLOCKER and MAJOR in a plan review a decision before tasks. Live runs on an installed copy showed an unattended agent deciding nine MAJORs, and a question for the maintainer keeping tasks from being written. Those runs never reached three scenarios, and the reviews found gaps that didn't block the merge. This issue covers both.

### Unverified behavior

None of these is a known defect. The text tests for each one pass, but nobody has watched an agent follow the text. Scenarios 4 and 5, an attended run that proposes its decisions and a maintainer question that cites only the test plan, passed in live runs on 2026-12-15 at 082de90d.

| # | Scenario | Setup | Passes when |
| --- | --- | --- | --- |
| 1 | A review goes on to decide its MAJORs | Auto-approve on. A plan with no BLOCKER and at least one MAJOR, changed since its last review | The same run writes the report, then fixes, defers, rejects, or escalates each MAJOR |
| 2 | A MAJOR is deferred or rejected | Auto-approve on. One MAJOR that is correct but doesn't matter to the outcome, and one that is wrong | The first has a filed issue and a `deferred` line, and the second has a `rejected` line naming the check |
| 3 | The agent's own edits are reviewed | Continue from scenario 1 after a fix | The next `/plan-review` is a review of the edited plan, and tasks don't start before it |

### Known gaps

Each gap below still exists on `main` at 406ccb22, checked on 2026-12-15 by reading the text and code. Gaps 1 to 9 keep the numbers the comments use. Gaps 6 and 7 aren't listed because cbaf9d23 fixed them.

1. **The report doesn't mark which BLOCKER waits on the maintainer.** Section 1's stop row and section 3's step 5 of `/plan-review` both depend on it. Since the report has no field for it, the agent infers it from the finding's evidence. If it guesses wrong, the run revises a BLOCKER it can't fix, or stops on one it could. Tasks still can't start after a wrong guess, since `/speckit.tasks` stops on the unanswered item in `plan.md`.
2. **A refused comment or edit isn't recorded.** The command grants `wfctl report-block issue-create` only. A deferral that finds a matching issue comments on it or edits it, and `writing-an-issue` records those refusals as `issue-comment` and `issue-edit`.
3. **The test plan contract doesn't mention the rule for private security findings.** The rule applies to a repository that doesn't set `file_security_findings`, and it keeps a finding's details out of `plan.md` and `test-plan.md`. cbaf9d23 added a pointer to the rule in `/speckit.tasks`. The contract describes how to write an escalation and its answer, and it has no pointer. The testing rubric would also grade an answer recorded without its outcome as a BLOCKER. This repository sets the key, so it isn't affected.
4. **An escalation with no finding behind it has no ID to name.** The same security rule asks for the finding's ID, and the entry's own `E` ID would do.
5. **`/speckit.tasks` records a maintainer's answer in one place, not two.** It puts the answer under the item in `plan.md` only. `/plan-review` also adds the test plan's `answered:` line, which opening the PR and the post-code testing review read. Without it, the maintainer is asked the same question again. The command also doesn't say where the answer goes when an escalation has no item.
8. **Four small wording fixes in `plan-review.md`.** Section 3's step 3 leaves the `answered:` line out of what a revise run may edit. "A decision only the maintainer makes" points to "the end of this section" instead of naming the security section, and a test asserts that wording. Its step 4 says later steps read only the `answered:` line, but `/speckit.tasks` accepts the item too. The opening list of modes leaves out that a review adds maintainer items to `plan.md`.
9. **No design record covers the full security exception.** `1039-plan-repeats-counted-from-report` describes the exception for the reassessment only. `/plan-review` also applies it to the item, the escalation, and the answer. The record's missing `Log` line was added in cbaf9d23.
10. **The repeat count drops when a fixed finding reopens.** `/plan-review` counts the findings in a `Repeats` family that are `fixed` now. When a later fix brings back an earlier defect, the next review marks that finding `open` again and the count goes down. For example, PR-001 is fixed, then PR-002 is added with `Repeats: PR-001`, and fixing PR-002 brings PR-001 back. The family has been fixed twice, but the count is one. This means the third fix goes ahead without the written reassessment.
11. **The security rule trusts whatever `origin/HEAD` points to.** `/plan-review` reads the setting with `git show origin/HEAD:wfctl.json`. After `git remote set-head origin <branch>`, that command reads the branch's copy, so a branch can turn the rule off for itself. This means the agent writes a security finding's details in `plan.md` and `test-plan.md`, which are both pushed. A pushed branch can't cause this alone, since `origin/HEAD` is local to the clone. `wfctl issue create --security` already refuses when the trunk or `origin`'s default branch is the branch checked out, and when no branch is checked out (`trunk_security_findings` in `wfctl/_review.py`). It also refuses when the clone doesn't fetch every branch.
12. **A third fix to the test plan has no place for its reassessment.** When a finding cites only `test-plan.md`, the only edit a revise run may make to `plan.md` is the "Open for the maintainer" item. The rule for repeated defects requires a `## Reassessment` section in `plan.md` before the third fix, so an unattended run can't follow both.
13. **The review reports carry details the rule keeps out of the plan files.** `plan-review.md` and `testing-review.md` hold each finding in full, and `wfctl store specs` pushes both. This gap existed before #1195. It stays open until the maintainer decides where those details may be stored, as described in #1175.

## Visualization

No drawing: the scenarios are a table, and each gap is one missing rule.

## Scope

In scope:

1. Run scenarios 1 to 3 in live sessions, and file a bug for any that fails.
2. Close gaps 1 to 5 and 8 to 12.
3. Use the #1182 history for gap 10 and verify the correction-count contract. Coordinate with #1224, which counts reviews for authorization, not corrections. Do not make a second history store.
4. Record the reported scenario 3 test-plan-only freshness failure against #912 and coordinate its fix there, with #502 as the generalized freshness owner. Verify the installed workflow after the fix; do not treat an undecided-finding text check as proof that all material test-plan edits invalidate evidence.

Out of scope:

1. The re-review scope, which #696 changed.
2. The finding record for plan and testing reviews (#1182).
3. MINOR findings (#1184).

Dependencies: #1182 merges first, since it edits `/plan-review` and `testing-review` too. Gap 13 waits on the storage policy in #1175.

## Decisions and constraints

1. The skill stays pipeline-neutral (`plan-review-boundaries`, proposed), so a marker for a maintainer item names "a decision reserved for a named decision-maker" rather than the plan's section heading.
2. The two report lines wfctl reads, the plan identity and the BLOCKER count, don't change.
3. Design gap 10 around the per-round finding history delivered by #1182 rather than a new storage format or manually maintained counter. The maintainer still accepts the amendment to `1039-plan-repeats-counted-from-report` before implementation. Establish whether the saved records distinguish actual corrections from repeated observations. A reopened finding does not erase earlier corrections, a carried fixed status does not add a correction, and related findings count toward the same rule only when evidence supports the association. Missing or incomplete history is unknown, not zero. Keep the two-correction reassessment rule and confidentiality policy unchanged.

Verified: a full review carries earlier findings forward under their IDs, and #1195 added a test for it (2026-12-14). A finding that reopens still lowers the count, as gap 10 says.
Verified: `main`'s `wfctl.json` sets `file_security_findings` to `true` (2026-12-15).

## Acceptance criteria

- [ ] Each of scenarios 1 to 3 has its result recorded here, as passed or linked to a bug, with the commit it ran on.
- [ ] Section 1's stop row identifies a maintainer-item BLOCKER from the report alone. Verified by a text-contract test.
- [ ] `/plan-review` grants the `issue-comment` and `issue-edit` forms of `wfctl report-block`. Verified by a test on its allowed tools.
- [ ] The test plan contract follows the security rule where it applies, and the testing rubric accepts its short answer. Verified by a text-contract test.
- [ ] An escalation with no finding behind it is named by its `E` ID where the security rule applies. Verified by a text-contract test.
- [ ] `/speckit.tasks` records an answer in both places, including for an escalation with no item. Verified by a text-contract test.
- [ ] A family fixed twice gets its reassessment before the third fix, including when an earlier fixed finding is open again. Verified by a test of the count, and by a live run.
- [ ] Repeated observations of a fixed finding do not increment the correction count, reopening does not reduce it, and two distinct corrections to one rule trigger reassessment even across finding IDs when their relationship is established. Verify the count against the persisted history, including an unrelated-rule negative control.
- [ ] Missing, incomplete, or unreadable history cannot establish a zero count or authorize an otherwise prohibited third correction. Recover the relevant evidence or escalate under existing authority; verify the missing-history path.
- [ ] Scenario 3 records the test-plan-only edit case and its outcome. Link the freshness correction to #912; distinguish the status observation from whether tasks actually advanced, which remains unverified until a live run.
- [ ] The security rule stays on when the branch checked out is the trunk or `origin`'s default branch, and when no branch is checked out. Verified by a test that points `origin/HEAD` at the feature branch.
- [ ] The revise rules and the reassessment rule agree on a third fix that cites only `test-plan.md`. Verified by a text-contract test.
- [ ] The wording fixes in gap 8 and the record change in gap 9 are made.

## References

- #1186, #1195, #1039
- #1182, which records each plan and testing review finding per round
- #1175, which decides where security details may be stored
- #912 and #502, test-plan and generalized evidence freshness
- #1224, review-round accounting for authorization, separate from correction counts

## Changes since filing

- 2026-12-14: the repeat count across a full review is covered by #1195, so it left the scope. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7717045039
- 2026-12-15: added the scenarios nobody has verified in a live run, with a setup and a pass condition for each. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7722458865
- 2026-12-15: added the gaps that code review of #1195 left, and renamed the issue to match.
- 2026-12-15: scenarios 4 and 5 passed in live runs, so they left the scope. Added gaps 5 to 9 from the last security and code reviews of #1195.
- 2026-12-15: checked every gap against `main` after #1195 merged. Gaps 6 and 7 left the scope, and gaps 3 and 9 got smaller, since cbaf9d23 fixed them in full or in part. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7735755563
- 2026-12-15: added gap 10, found by CodeRabbit on #1195. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7732498968
- 2026-12-15: added gaps 11 and 12, which the maintainer accepted as follow-ups. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7738056566
- 2026-12-15: added gap 13, which waits on #1175. https://github.com/aamarin/wfctl/issues/1190#issuecomment-7735755563
- 2026-12-15: the title now says three scenarios, since 4 and 5 passed.
- 2026-12-15: selected #1182's persisted round history as the design basis for gap 10, subject to verifying its evidence contract and accepting the record amendment. Added the scenario 3 freshness observation and coordinated its owning issue.
# Plan review scan for #1438

## Review 2026-12-29T01:52Z

- Verdict: unsatisfied
- Reviewed: plan.md 5b1feec2ed27ac2154119b39086584eed16c4950, spec.md ccf25313feb7a18adc641d8d2697370b595b8ba9, design.md a74e74dc411a76d8d1e56a1dbe404c6d6a929943, research.md fd2fff000e023e6815988e67c062c84cb54d6400, data-model.md 3df2bc63ea256203fd6f49ec3f6d06c5e917e62d, quickstart.md 8773bdd422656267cd43afa67e0c4642733e0cde, contracts/commands.md cc8ac9b85668e07dd00128cb26860e366c5131c3, contracts/validation.md 6a1a4739130fda97527b9130c13414a84e801909, agreed-scope.md d7c64ffcb46770bd5ab5761e7d898d8b3444c074, test-plan.md (planned part) 4e5e7fdae4368622e5372747caa0eab089f39177, testing-review.md 992f28499a9fe77f364a6055360f16f5c180bf15, docs/architecture/history-use-follows-permission.md 32da5d39aafff90e22fcbaf770a90a6a1261c5f2, docs/architecture/developer-approves-saved-guidance.md 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03, docs/architecture/design/1438-history-analysis-own-folder.md 77ac0aac24efcf4993d139f7be3bff4739e8a4a5, docs/architecture/scans/1438-evaluation.md 1ad165dc814bef6bca6c69a0218b006c5b0cb50f, docs/architecture/scans/1438-experiment/first_history.sh 57ae4a800ae259c1f57b150fef14507004b457ed, docs/architecture/scans/1438-experiment/harder_history.py fe8215d74804f5d7d994265848a1a93a6ddf9e77, .specify/memory/constitution.md absent
- Review type: full (first review)
- Open: BLOCKER 6 · MAJOR 42 · MINOR 6 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1438-history-analysis-skill/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-004, PR-053) |
| Requirements and traceability | Outstanding (PR-048, PR-049, PR-050, PR-051, PR-052, PR-054) |
| Architecture and boundaries | Outstanding (PR-042, PR-043, PR-044) |
| Adversarial implementation and verification | Outstanding (PR-041, PR-045, PR-046, PR-047) |
| Testing adequacy | Outstanding (PR-001 to PR-040, carried from TR-001 to TR-040) |
| Security and reliability | Outstanding (PR-041, PR-045, PR-046, PR-049) |

### Findings

- **PR-001, BLOCKER, open.** TR-001, No case changes a rule between the display and `save`, so threat T5 goes unshown.
- **PR-002, BLOCKER, open.** TR-002, No case gives another answer at the `send` prompt, or checks that nothing is prepared before it.
- **PR-003, BLOCKER, open.** TR-003, Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses.
- **PR-004, BLOCKER, open.** TR-004, The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run.
- **PR-005, BLOCKER, open.** TR-005, No source says which time zone decides the cutoff, and C15 uses only UTC.
- **PR-006, MAJOR, open.** TR-006, No case covers a missing or unsure answer about where a rule came from.
- **PR-007, MAJOR, open.** TR-007, No case checks that the report shows contrary changes.
- **PR-008, MAJOR, open.** TR-008, No case checks the three labels in the report.
- **PR-009, MAJOR, open.** TR-009, No case covers the limit of ten questions.
- **PR-010, MAJOR, open.** TR-010, No case checks that a finished report lists denied projects and the changes left out.
- **PR-011, MAJOR, open.** TR-011, C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing.
- **PR-012, MAJOR, open.** TR-012, No case names an ended permission or a deletion request during a run.
- **PR-013, MAJOR, open.** TR-013, AC2's missing code has no obligation, and nothing shows it's listed as a gap.
- **PR-014, MAJOR, open.** TR-014, Nothing tests that only the developer can read the private folder.
- **PR-015, MAJOR, open.** TR-015, C6 leaves out the size, license headers, and counts, and nothing keeps issue text out.
- **PR-016, MAJOR, open.** TR-016, No case compares what's prepared with the list the developer saw at `send`.
- **PR-017, MAJOR, open.** TR-017, Forks and copies are tested only for AI help, not for the other reasons a project is refused.
- **PR-018, MAJOR, open.** TR-018, No case answers "not sure" when asked whose an account is.
- **PR-019, MAJOR, open.** TR-019, C68 has no undated AI sign, and no sign from after the cutoff that keeps the project.
- **PR-020, MAJOR, open.** TR-020, No case covers a developer who claims only part of a commit.
- **PR-021, MAJOR, open.** TR-021, The record's swap test, which shows that no other module applies the rules, isn't in the plan.
- **PR-022, MAJOR, open.** TR-022, C71 covers one of the three limits O63 names.
- **PR-023, MAJOR, open.** TR-023, The explanations AC4 asks for come from the agent, and only a unit test covers them.
- **PR-024, MAJOR, open.** TR-024, C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first.
- **PR-025, MAJOR, open.** TR-025, The ten runs in E1 leave out C51's run, and two of them have no case.
- **PR-026, MAJOR, open.** TR-026, Threat L1, a private solo project that must be let through, has no obligation of its own.
- **PR-027, MAJOR, open.** TR-027, Threat S2, a commit message that claims a confirmed preference, has no case.
- **PR-028, MAJOR, open.** TR-028, C69 doesn't cover a description that names both a saved rule and one the developer turned down.
- **PR-029, MAJOR, open.** TR-029, No case shows the earlier rejection when a rule comes back from other choices.
- **PR-030, MAJOR, open.** TR-030, No case has a finished `SKILL.md` without its report.
- **PR-031, MAJOR, open.** TR-031, C55 treats an empty folder as the sign of a missing session, so other files would hide one.
- **PR-032, MAJOR, open.** TR-032, The quote check reads files the agent can edit, and no case covers that.
- **PR-033, MAJOR, open.** TR-033, C30 has no alternate forms or near miss, although P1 rests on it.
- **PR-034, MAJOR, open.** TR-034, No case covers a saved process ID that now belongs to another program.
- **PR-035, MAJOR, open.** TR-035, No case covers a damaged `state.json` after a crash, or malformed decisions and exports.
- **PR-036, MAJOR, open.** TR-036, P8's reason ignores macOS, which the plan targets and nobody has tried.
- **PR-037, MAJOR, open.** TR-037, No case checks that the report says when the layout check didn't run.
- **PR-038, MAJOR, open.** TR-038, No case refuses a Gerrit export outside the example.
- **PR-039, MINOR, open.** TR-039, SC-008 and SC-009 aren't cited by the obligations that show them.
- **PR-040, MINOR, open.** TR-040, The wheel half of C47 can't fail before the code, but it's marked `yes`.
- **PR-041, BLOCKER, open.** Nothing detects missing commits, so a shallow clone passes as a whole project.
- **PR-042, MAJOR, open.** The agent's files have no fields for several labels #1371's script requires.
- **PR-043, MAJOR, open.** The plan doesn't say which of the script's two results a candidate needs.
- **PR-044, MAJOR, open.** The agent has no way to report early AI help, and the stop note has no format.
- **PR-045, MAJOR, open.** Both commands clean up a leftover run before they check whether it is still open.
- **PR-046, MAJOR, open.** The plan doesn't say what identifies a tested agent or who adds one to the list.
- **PR-047, MAJOR, open.** Nothing makes the agent load the analysis skill.
- **PR-048, MAJOR, open.** The two runs on the earlier histories can't test what they're meant to.
- **PR-049, MAJOR, open.** Two rules on what is sent and stored have no approach in the plan.
- **PR-050, MAJOR, open.** One scenario has the report quote the developer's old text, which FR-061 forbids.
- **PR-051, MINOR, open.** The account-name check can match only the developer's own names and tools.
- **PR-052, MINOR, open.** The message for another person's account leaves out the required list.
- **PR-053, MINOR, open.** The light verify run selects no tests for the new folder.
- **PR-054, MINOR, open.** The design still lists both records as open questions.

Each one stands because nothing has been changed since the review. PR-005 waits on the maintainer. The evidence for each is in the report.

## Review 2026-12-29T07:46Z

- Verdict: unsatisfied
- Reviewed: plan.md 563408c2e65b7cdd09eb419cbe7d3254ad3b8849, spec.md 75f40c45847fa1aced8625b40959d6464d959937, design.md b3688358fafa01e47a6fd877b45221ebcb30cd4c, research.md 04e4d5e1a566b6d8d632f376b291c2a016c89f18, data-model.md 1b98f411a7fdc781b47578006f41af02ff26b9a0, quickstart.md 34238d22c7d42dc99bbc5379ac4e5e40d26ff9b5, contracts/commands.md 20aaef56e32a82a520eac0d5ebb765b53d8f7136, contracts/validation.md ed8c209e0c5d4dc524e93a980218a493c076bb5c, agreed-scope.md fd9519929c0fa299b89a6f1b138c747c7e64db76, test-plan.md (planned part) 7b45b6d99dd1aa95c7184440aaaac7f828310e05, testing-review.md 62be20ccb70456bb6801a3fab8ff21bd76a656bc, correction-strategy.md 3ebf06155032312fb67b70c35b5bfb085026f726, docs/architecture/agent-reads-only-approved-history.md 0dc1bd7193039b1fdbae7de0c37585c82cad7c92, docs/architecture/history-use-follows-permission.md 32da5d39aafff90e22fcbaf770a90a6a1261c5f2, docs/architecture/developer-approves-saved-guidance.md 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03, docs/architecture/design/1438-history-analysis-own-folder.md 4b09a00cb8d35f0c6998ea2d9883c7dbff59a72b, docs/architecture/scans/1438-evaluation.md 1ad165dc814bef6bca6c69a0218b006c5b0cb50f, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 5 · MAJOR 24 · MINOR 10 · Fixed since the earlier review: 54
- Detail: /home/pfms/wfctl-specs/1438-history-analysis-skill/plan-review.md
- Reason: correction
- From fixes: 0

`From fixes` counts the first round's findings, and nothing was fixed before that round. In this round, the reviewer says round 1 corrections caused 23 of the 39 open findings and part of PR-060. Two of the 23, PR-075 and PR-076, are decisions that wait on the maintainer and not defects.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-076, PR-082, PR-083, PR-084, PR-086, PR-089, PR-090, PR-092, PR-093) |
| Architecture and boundaries | Outstanding (PR-075, PR-080, PR-087, PR-088) |
| Adversarial implementation and verification | Outstanding (PR-078, PR-079, PR-081, PR-085, PR-091) |
| Testing adequacy | Outstanding (PR-055 to PR-074, carried from TR-041 to TR-060) |
| Security and reliability | Outstanding (PR-055, PR-064, PR-077, PR-089, PR-091) |

### Findings

- **PR-055, BLOCKER, open.** No case sets `client_material` to `yes` or gives another owner, so code that only checks the field is filled in would pass.
- **PR-056, BLOCKER, open.** C110 says a damaged `discarded.json` is never overwritten. No source says so, and it conflicts with FR-018. Waits on the maintainer.
- **PR-057, MAJOR, open.** TR-043, C96 and C27 miss four ways a run can be deleted after `send`.
- **PR-058, MAJOR, open.** TR-044, C102 expects one result for fields that have several.
- **PR-059, MAJOR, open.** TR-045, The test plan doesn't say which cases need bubblewrap.
- **PR-060, MAJOR, open.** TR-046, No case checks that the instructions tell the agent to write a stop note.
- **PR-061, MAJOR, open.** TR-047, C45 has no quote cited to the wrong change.
- **PR-062, MAJOR, open.** TR-048, C26 leaves out whether anything was sent.
- **PR-063, MAJOR, open.** TR-049, C15 never separates the author date from the commit date.
- **PR-064, MAJOR, open.** TR-050, C95 plants only keys, and no document lists the patterns.
- **PR-065, MAJOR, open.** TR-051, C100 never answers `no` about a missing number.
- **PR-066, MAJOR, open.** TR-052, C74 leaves out three ways a candidate can be wrong.
- **PR-067, MAJOR, open.** TR-053, No case reads the hypothesis or the framework's name in the report.
- **PR-068, MAJOR, open.** TR-054, No case shows which changes weren't read, or how a claim of originality is kept out.
- **PR-069, MAJOR, open.** TR-055, Two changes to this repository's checks have no obligation.
- **PR-070, MAJOR, open.** TR-056, No case shows the extra files in the list.
- **PR-071, MAJOR, open.** TR-057, No case has an edited report when `discard` reads the sent list.
- **PR-072, MAJOR, open.** TR-058, C20 contradicts the spec for an agent that reads Ctrl-C as a key.
- **PR-073, MINOR, open.** TR-059, Five threats aren't cited by the obligations that show them.
- **PR-074, MINOR, open.** TR-060, O81 leaves out two limits the guide has to state.
- **PR-075, BLOCKER, open.** `agent-reads-only-approved-history.md` is proposed, and the plan is built on it. Waits on the maintainer.
- **PR-076, BLOCKER, open.** The plan reserves E2 and E4 for the maintainer and records no answer. Waits on the maintainer.
- **PR-077, BLOCKER, open.** The plan and the record say the agent can't reach the developer's desktop. The shared network leaves abstract sockets open.
- **PR-078, MAJOR, open.** The layout-only check needs code that's gone or changed by the time it runs.
- **PR-079, MAJOR, open.** A crash after `save` loses the list of what was sent.
- **PR-080, MAJOR, open.** The GitHub export doesn't have the last-edit date the cutoff needs.
- **PR-081, MAJOR, open.** The agent decides whether a quote is code, and nothing checks it.
- **PR-082, MAJOR, open.** `decisions.json` can't say which piece an answer is about, or which answer is current.
- **PR-083, MAJOR, open.** Nothing says how a turned-down rule is recognized when it comes back.
- **PR-084, MAJOR, open.** A service account is treated as a bot, so ordinary merges can be left out.
- **PR-085, MAJOR, open.** The listed Git commands miss files added in a merge and people who made tags.
- **PR-086, MINOR, open.** Nothing says how a command finds the open run, or the agent that's still running.
- **PR-087, MINOR, open.** Step 4 of the order of work needs rules that step 5 builds.
- **PR-088, MINOR, open.** Installing bubblewrap may not be enough in CI, and one check can pass for the wrong reason.
- **PR-089, MINOR, open.** The terminal refusal has no message, and a Linux console has a second way to type.
- **PR-090, MINOR, open.** `back` leaves out how the agent learns what to change.
- **PR-091, MINOR, open.** The plan never says that scripts ignore links the agent leaves.
- **PR-092, MINOR, open.** Two cases list folder contents that don't match the data model.
- **PR-093, MINOR, open.** Nothing marks a finished report as coming from the example.
- **PR-001 to PR-054, fixed.** Fixed by the round 1 corrections. The report says what fixed each one.

Each open one stands because nothing has been changed since the review. The evidence for each is in the report.

## Review 2026-12-29T21:06Z

- Verdict: satisfied
- Reviewed: plan.md be3b8f2dd4eb5039cb77353d283d3e5a127f6b23, spec.md 0eebcf79a3513050f1f99d717cabd77ac5da5133, design.md 5df3984756abb5f00881e86270c10e7ccfaed2bf, research.md 6bb33bf0e1a80b2cd6c598646c67fc66fc41b708, data-model.md 702af7c0ff80e929c4e8493fc75600910e7cbc13, quickstart.md fca3dcf219acc05708309fb4419f1cc46183213e, contracts/commands.md 0f7f9aca9810fbe8cc4f5f4c9ff9af95da1b1a53, contracts/validation.md afacccb87fd441b576ccb7820007111daf9fcd51, agreed-scope.md 69b95ea597a21f2feb0fc411326cd06849815d6c, test-plan.md (planned part) 0b163e1b3d570f1212d92a24dac74f4cab89b19a, testing-review.md 21f19c550ba98a715acb521e8e0925ed24a2644d, deferred-work.md 5212e27f4a030f30ad413086dbdf0df41c156c03, docs/architecture/scans/1371-evaluation.md 5a27362402f2a3034c73291546c39991a883cbce, docs/architecture/developer-confirms-profile-guidance.md 1f376b69828200edb95ec1208cd9acdd9ebea4e9, docs/architecture/design/1438-history-analysis-own-folder.md 4c87d164cdd40ff840c543f78b70eee7a65b2697, docs/architecture/scans/1438-evaluation.md 1ad165dc814bef6bca6c69a0218b006c5b0cb50f, docs/architecture/scans/1438-experiment/harder_history.py fe8215d74804f5d7d994265848a1a93a6ddf9e77, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, plan-review.plan.md (base) 563408c2e65b7cdd09eb419cbe7d3254ad3b8849, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 21 · MINOR 6 · Fixed since the earlier review: 39
- Detail: /home/pfms/wfctl-specs/1438-history-analysis-skill/plan-review.md
- Reason: changed-input
- From fixes: 23

`Fixed since the earlier review` follows the report's two statuses. Of the 39, 10 are addressed in the plan, 8 no longer apply, and 21 are still open on #1461 and weren't fixed. PR-055, PR-064, PR-077, PR-089, and PR-091 are security findings, and nobody has accepted their risk.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-097) |
| Requirements and traceability | Outstanding (PR-096, PR-098, PR-099) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-094, PR-095, PR-100) |
| Testing adequacy | Outstanding (PR-101 to PR-120, carried from TR-061 to TR-080) |
| Security and reliability | Outstanding (PR-094, PR-095) |

### Findings

- **PR-094, MAJOR, open.** `git show --remerge-diff` runs a merge program the repository configures, which the plan says can't happen.
- **PR-095, MAJOR, open.** Reading a partial clone fetches from its remote, and the coverage report doesn't name one.
- **PR-096, MAJOR, open.** Three spec requirements restate #1371's rules without their conditions, and give a different result.
- **PR-097, MAJOR, open.** The family of findings that starts at PR-041 has three fixes and no reassessment in the plan.
- **PR-098, MINOR, open.** FR-015 can be read as writing no evidence file when nothing is confirmed.
- **PR-099, MINOR, open.** The usage guide leaves out what the developer does with the finished files.
- **PR-100, MINOR, open.** The research the plan cites used scripts that the plan leaves out.
- **PR-101, MAJOR, open.** TR-061, Nothing checks which files the agent opened, so a run could read a repository nobody named, or the expected results.
- **PR-102, MAJOR, open.** TR-062, O83 is checked only after run 1, so a fetch in the shallow clone during run 2 goes unnoticed.
- **PR-103, MAJOR, open.** TR-063, Nothing shows that a scan runs none of a repository's code, such as a configured diff program.
- **PR-104, MAJOR, open.** TR-064, No decision sits only on another branch or tag, so a scan of main alone passes.
- **PR-105, MAJOR, open.** TR-065, Nobody compares the coverage report with the full log, so silently skipped commits pass.
- **PR-106, MAJOR, open.** TR-066, No case has a developer's answer that conflicts with the history, or a reason given only today.
- **PR-107, MAJOR, open.** TR-067, The planned history has no commit with mixed ownership and no choice a reviewer required.
- **PR-108, MAJOR, open.** TR-068, O89 counts five candidates while the plan plants more, and the preference that changed over time has no expected result.
- **PR-109, MAJOR, open.** TR-069, Nothing judges a candidate nobody planted, so a run full of trivial ones passes.
- **PR-110, MAJOR, open.** TR-070, No case checks that SKILL.md has the parts FR-016 requires, such as putting security and project rules first.
- **PR-111, MAJOR, open.** TR-071, The search of SKILL.md leaves out copied commit messages and private facts.
- **PR-112, MAJOR, open.** TR-072, Nothing compares the text the developer agreed to with the saved SKILL.md, and P5's "no" relies on them matching.
- **PR-113, MAJOR, open.** TR-073, The plan names folders by date, so a second scan on the same day can overwrite a profile, and C117 doesn't try it.
- **PR-114, MAJOR, open.** TR-074, C116 corrects a saved rule only in the session that wrote it, and O102 leaves out the developer's approval.
- **PR-115, MAJOR, open.** TR-075, C119 doesn't name the rule or the tasks, so it can pass on code an agent would write without the profile.
- **PR-116, MAJOR, open.** TR-076, The developer confirms nothing in run 2, so no decision there has a period for O105 to check.
- **PR-117, MAJOR, open.** TR-077, C115 looks only for copied headings, so a copy of the rules' text passes.
- **PR-118, MINOR, open.** TR-078, O94 leaves out wfctl's own folders, and nothing says what "private" means for the profile's folder.
- **PR-119, MINOR, open.** TR-079, The Inputs table leaves out #1371's rules, so a change to them wouldn't mark the plan as out of date.
- **PR-120, MINOR, open.** TR-080, C114 and C115 would first fail on a missing file, which the plan contract doesn't accept as evidence.
- **PR-001 to PR-054, fixed.** Fixed in the earlier plan.
- **PR-055 to PR-093, fixed in this plan only.** The paragraph under `From fixes` says what that means for each group, and `deferred-work.md` lists each one.

Each open one stands because nothing has been changed since the review. The evidence for each is in the report.

## Sign-off 2026-12-30T03:28Z

- Signed off: plan.md 535863ad56446debb099d3e38e86c2c4707c83ba
- Reason: Reviewed the consolidated corrections; no scope or architecture change
- Reviewed copy: compared

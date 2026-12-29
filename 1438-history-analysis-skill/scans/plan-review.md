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

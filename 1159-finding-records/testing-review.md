# Testing review: Finding records and install history (#1159, #1125)

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ac292b770ef9faa2a74e4df0cd27752f8fa0453e | test plan |
| design.md | 5033723074d82d580bc569ec591c3ab6fea14f18 | design |
| spec.md | b93f0fe848416beda8be676c939afc0a6406189f | requirements |
| issue #1159 | 4be2ec103206d9bdf22c8b45890fb005cc7c295f | issue |
| issue #1125 | e4dfbe25d95d4d91739b98cb3e57a31900f87daf | issue |
| issue #1182 | 6e83ae24399f34f21b48e073c6d76852c0251120 | issue (the later PR E3's answer names) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 | record |
| plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a | plan |
| research.md | 689fc86acfb07c1ed5c4e82891f3f5f71cd3e67d | plan |
| data-model.md | 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b | plan |
| quickstart.md | aeb2137839e3112f06bce477e5eabe07babc958b | plan |
| contracts/review-findings.md | 1ef7999f0b11b70581492c2d1d1d56276c8d1115 | contract |
| contracts/measure-findings.md | 61832d1254f63a4011cda52c6a0246b491b4aafb | contract |
| docs/architecture/finding-records-beside-reports.md | 6919bb2f4a355d686b31976c912b298fc53a927d | record (accepted, amended by the branch, read as a source; threat model W1 to W10, A1 to A5) |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e | record (accepted, edited by the branch, read as a source) |
| docs/architecture/design/1159-finding-identity-from-report-position.md | a868efe0a6145a098e4b46accf203fb507a841c4 | record (proposed, edited by the branch, read as a source) |

Every identity in the plan's `Inputs` table matches the file it names, including issue #1159 (4be2ec10) and the new issue #1182 row (6e83ae24). The three records the branch edits have no row in the plan, which the plan contract allows for a file the change edits.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of d03bcf558c9f6da292a8eeadc7d76cde8d67f358
- Context: fresh
- Rubric: every part (cross-references 1 - 5, requirement and risk coverage, invariants, expected outcomes, scenario selection, test levels, reuse, failure families, completion criteria; exemption claims not applicable, since none is claimed)

The cross-references still hold over all 69 obligations and 61 cases, and `## Assessment` is still the first cut heading, after `Completion criteria`.

Since the earlier review, the plan changed the Inputs table, E3, and E3's `answered:` line, and nothing else. E3 now quotes #1039's two criteria as the issue gives them: "keyed by feature and finding ID (such as `PR-053`)" and "`wfctl status` reports a plan review pass marked done while a MAJOR in its report has no disposition", with holding left to #100. The `answered:` line places all three plan review criteria in #1182. Issue #1182's Scope lists the keyed-by-ID record, an undecided finding carried unchanged across rounds, and the `wfctl status` report, and its acceptance criteria give one test each for the keyed record, the two-round MAJOR, and `wfctl status`. #1182 also says "This issue carries the two criteria #1039 added to #1159" and "#1159 closes with this issue's PR", and the amended `finding-records-beside-reports` (Consequences, and its 2026-12-14 `amended` Log line) puts plan review and testing review records in a later PR. The maintainer's approval in conversation can't be read from a file. The reviewer takes it from the `answered:` line, which names the maintainer and PR-053 and PR-054, the plan review's copies of TR-025 and TR-026. TR-022 to TR-024 and TR-027 are unchanged in the plan and stay open.

## Findings

### TR-001 · BLOCKER · fixed

- About: O28, C17, test levels (walkthrough rule)
- Evidence: the plan before round 2 had C17 follow only `fanning-out-code-review` Step 5, while the branch also edits `code-review`, `reviewing-security`, and Step 4.
- Why it matters: two of the three edited skills would have shipped unexercised.
- Response: fixed in round 2. test-plan.md § Cases C17 runs all three installed skills.

### TR-002 · MAJOR · fixed

- About: spec.md US1 scenario 7, O36, C29
- Evidence: the plan before round 2 had no obligation for US1 scenario 7.
- Why it matters: a re-judge that refuses any edited report would have passed C29 and broken scenario 7.
- Response: fixed in round 2. test-plan.md § Obligations O46 and § Cases C37.

### TR-003 · MAJOR · fixed

- About: O6, C7, spec.md Edge Cases, data-model.md rules 3 and 4
- Evidence: round 2 found no case for an unknown slot, two entries for one finding, or `n` of 0.
- Why it matters: a duplicate entry would double a finding's count in measure.
- Response: fixed. test-plan.md § Obligations O47 and § Cases C38.

### TR-004 · MAJOR · fixed

- About: FR-002, P10
- Evidence: round 2 found no case feeding a malformed table file.
- Why it matters: a traceback instead of a `✗` line would have passed every listed case.
- Response: fixed. test-plan.md § Obligations O48 and § Cases C39. P10 names C39.

### TR-005 · MAJOR · fixed

- About: contracts/review-findings.md, research.md R9
- Evidence: round 2 found no case for a refused re-record.
- Why it matters: code that truncates `findings.json` before validating would have passed.
- Response: fixed. test-plan.md § Obligations O49 and § Cases C40.

### TR-006 · BLOCKER · fixed

- About: O29, C9, threat model W5 and W7
- Evidence: round 2 found C9 used only `security` group entries and didn't say the refusal names the field.
- Why it matters: a marked `code` entry or an `audit` group's entry would have stored its summary.
- Response: fixed. test-plan.md § Obligations O50 and § Cases C41, and C42 for a `same_as` duplicate.

### TR-007 · MAJOR · fixed

- About: O9, C10, FR-016
- Evidence: round 2 found no fixture for a later run that raises the finding again, or a failed or earlier `verify`.
- Why it matters: code that marks any later covering run as verified would have passed C10.
- Response: fixed. test-plan.md § Obligations O52 and § Cases C43.

### TR-008 · MAJOR · fixed

- About: O3, C3, issue #1159 Scope
- Evidence: round 2 found no case accepting a within-run `same_as`.
- Why it matters: code that refuses or miscounts a within-run duplicate would have passed.
- Response: fixed. test-plan.md § Obligations O53 and § Cases C44.

### TR-009 · MAJOR · fixed

- About: O30, C26, spec.md US3 scenario 4
- Evidence: round 2 found no case recording a security entry as `unverified` with evidence kind `issue`.
- Why it matters: code that refuses `issue` on a security entry would have passed.
- Response: fixed. test-plan.md § Obligations O54 and § Cases C45.

### TR-010 · MAJOR · fixed

- About: O22, FR-014, SC-002
- Evidence: round 2 found no case naming `by_disposition`, `by_evidence`, or group totals.
- Why it matters: those are the counts #1038 reads.
- Response: fixed. test-plan.md § Obligations O55 and § Cases C46.

### TR-011 · MAJOR · fixed

- About: O10, C11, FR-017
- Evidence: round 2 found C11 covered only `base`.
- Why it matters: a `claude`-layer install could have left no history.
- Response: fixed. test-plan.md § Obligations O56 and § Cases C47.

### TR-012 · MAJOR · fixed

- About: Failure families P6, C22
- Evidence: round 2 found P6 marked `no` while two fallbacks exist.
- Why it matters: an install event overriding a run's own bundle would have passed.
- Response: fixed. test-plan.md § Failure families P6 names C48 and C32, and § Obligations O57 and § Cases C48.

### TR-013 · MAJOR · fixed

- About: SC-005
- Evidence: round 2 found no obligation for SC-005.
- Why it matters: nothing would have shown each issue's tests pass without the other's code.
- Response: fixed. test-plan.md § Obligations O58 and § Cases C49.

### TR-014 · MAJOR · fixed

- About: invariants
- Evidence: round 2 found no obligation showing a run completes and the agent sign-off works with no `findings.json`.
- Why it matters: a change coupling completion to the table would have gone unseen.
- Response: fixed. test-plan.md § Obligations O59 and § Cases C50.

### TR-015 · MINOR · fixed

- About: O4, C4, C5, research.md R4
- Evidence: round 2 found C4 and C5 used `applied` only.
- Why it matters: the `accepted` path and abbreviation handling would have gone untested.
- Response: fixed. test-plan.md § Obligations O60 and § Cases C51.

### TR-016 · MINOR · fixed

- About: Escalations E2
- Evidence: round 2 found E2's held text pointing at the withdrawn O8.
- Why it matters: a reader following E2 would have landed on a withdrawn row.
- Response: fixed. test-plan.md § Escalations E2 now names O29 and O50.

### TR-017 · MINOR · fixed

- About: Completion criteria, FR-018, FR-021
- Evidence: round 2 found the criteria omitted `wfctl doctor`, and `source_commit` and the interval boundary had no case.
- Why it matters: a check the spec names was missing from the criteria.
- Response: fixed. test-plan.md § Completion criteria and § Cases C52 and C53.

### TR-018 · MINOR · fixed

- About: C17 steps (1) and (3), FR-012d, FR-012f, research.md R14
- Evidence: round 2 found C17 named no seeded defect or Approve-with-concern report, and step (3) didn't check the kept copy.
- Why it matters: a walkthrough on a clean diff would have shown nothing about FR-012d.
- Response: fixed. test-plan.md § Cases C17, with C56 and now C61 for wfctl's own part of R14.

### TR-019 · BLOCKER · fixed

- About: O29, O43, threat model W4 and W6
- Evidence: round 2 found no case asserting a security entry's stored record has no `commits` key, and no case for W6's `rule`.
- Why it matters: a SHA beside "security finding" in a pushed file is the disclosure the control exists to prevent.
- Response: fixed. test-plan.md § Cases C41.

### TR-020 · MAJOR · fixed

- About: O44, C35, research.md R12
- Evidence: round 2 found no case past the 120-second edge, with another version, or with the transcript before the event.
- Why it matters: code matching on time or version alone would have passed C35.
- Response: fixed. test-plan.md § Cases C54.

### TR-021 · MAJOR · fixed

- About: O24, C23, C25, P1, FR-012a, research.md R2
- Evidence: round 2 found no case for `3. minor:`, `Nit:`, or a `# Finding` heading with its severity line.
- Why it matters: code dropping the numbered-list branch, or refusing every `# Finding` heading, would have passed.
- Response: fixed. test-plan.md § Cases C55, and P1 names it.

### TR-022 · MAJOR · open

- About: O66, C59, data-model.md rule 4, research.md R5 and R8, FR-013a
- Evidence: test-plan.md § Cases C59 still checks only that, with the trunk opted in, an applied `security` entry keeps its summary, ref, rule, and commits, has no `withheld` key, and reads verified. It doesn't check the entry is still a security finding. data-model.md rule 4 says "`security` is written as `true` for every security finding, including one in the security group", and research.md R8 makes `opted_in` a parameter of `withheld_fields` alone. research.md R5's `deferred` refusal and R7's `held` pairing don't depend on the setting, and FR-013a counts security findings separately in measure.
- Why it matters: code that treats an opted-in security entry as an ordinary finding, for example by short-circuiting `is_security_finding` when the trunk opts in, passes C59. That code drops the entry from `findings.security` counts, leaves out `security: true`, accepts a `deferred` security finding, and refuses `held`.
- Response: extend C59 so the stored entry carries `security: true` and measure counts it under `findings.security`. Add, under the same opted-in trunk, a `security` entry with disposition `deferred` that's refused, and an `unverified` entry with kind `held` that records.

### TR-023 · MINOR · open

- About: Obligations preamble (the issue split)
- Evidence: test-plan.md § Obligations lists #1159's obligations as "O63 to O65, O68, and O69", #1125's ending with "O62", O58 for the split, and O15 and O16 as shared. O66 and O67 are still in none of these lists.
- Why it matters: C49 reverts each issue's commits and runs its test files, and a reader using the split can't place O66 and O67. plan.md puts C59 and C60 in `tests/test_findings.py`, so they're #1159's.
- Response: add O66 and O67 to #1159's list in the preamble.

### TR-024 · MINOR · open

- About: C45, the note after `Cases` that pins the setting off
- Evidence: test-plan.md § Cases still says "C9, C26, C34, C41, and C42 run against a trunk that leaves `file_security_findings` off". C45 records a `security` entry with no `ref`, which research.md R7 allows only when `withheld_fields` withholds its `ref`, and R8 withholds nothing when the trunk opts in.
- Why it matters: C45 passes by whatever the fixture's trunk defaults to, such as a read refusal (W10), which is a different path from the setting being off.
- Response: add C45 to the list of cases that pin `file_security_findings` off.

### TR-025 · BLOCKER · fixed

- About: Inputs (issue #1159), Escalations E3
- Evidence: test-plan.md § Inputs gave issue #1159 as 6448b625ee4e405c7adf0defe0cc9fedf5b027b6 while `wfctl issue content 1159` hashed to 4be2ec103206d9bdf22c8b45890fb005cc7c295f, and E3 quoted only the "over two plan review rounds" criterion, not the keyed-by-ID or `wfctl status` criteria #1039 added.
- Why it matters: the plan was written against an earlier issue body, so a reader of E3 and its answer couldn't tell whether the two later criteria were deferred with it or never read.
- Response: fixed. test-plan.md § Inputs now gives issue #1159 as 4be2ec103206d9bdf22c8b45890fb005cc7c295f, which matches, and adds issue #1182. § Escalations E3 quotes both of #1039's criteria, and its `answered:` line under § Open clarifications places all three in #1182.

### TR-026 · BLOCKER · fixed

- About: issue #1159's `wfctl status` criterion, Escalations E3
- Evidence: issue #1159 asks that "`wfctl status` reports a plan review pass marked done while a MAJOR in its report has no disposition". test-plan.md had no obligation, escalation, or deferral for it, and E3's answer covered only the record's design, which a status report isn't.
- Why it matters: if the criterion belonged to this branch, code written from the plan would ship with no test for it. If it was deferred, nothing in the plan said so.
- Response: fixed. test-plan.md § Escalations E3 now names the criterion, and the E3 `answered:` line under § Open clarifications, from the maintainer (conversation, 2026-12-14, approving the fix for PR-053 and PR-054), places it in #1182 with no obligation in this branch. Issue #1182's Scope and acceptance criteria carry the `wfctl status` report, with holding left to #100.
- Decides: maintainer

### TR-027 · MINOR · open

- About: Failure families P5, C61
- Evidence: test-plan.md § Failure families P5 names "C56: wfctl, not the coordinator, compares a format correction." research.md R14 says wfctl writes the copy itself "As a result, a corrected report can't skip the comparison", which is the other half of the same P5 defense, and C61 shows it. P5 doesn't name C61.
- Why it matters: a reader checking P5 sees only the comparison and not that the coordinator can't avoid it by keeping no copy.
- Response: add C61 to P5's row.

## Disagreements

None.

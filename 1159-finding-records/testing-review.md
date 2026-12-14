# Testing review: Finding records and install history (#1159, #1125)

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | fc66131a81d74616a0236468015c8e8e8cda4845 | test plan |
| design.md | 5033723074d82d580bc569ec591c3ab6fea14f18 | design |
| spec.md | b93f0fe848416beda8be676c939afc0a6406189f | requirements |
| issue #1159 | 1d6d9fcde306422cd1ad1ebc10b8609870be11d9 | issue |
| issue #1125 | e4dfbe25d95d4d91739b98cb3e57a31900f87daf | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 | record |
| plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a | plan |
| research.md | 6f8bd2a0eccb4493d6295bc5d37b9db763c54c75 | plan |
| data-model.md | 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b | plan |
| quickstart.md | aeb2137839e3112f06bce477e5eabe07babc958b | plan |
| contracts/review-findings.md | 1ef7999f0b11b70581492c2d1d1d56276c8d1115 | contract |
| contracts/measure-findings.md | 61832d1254f63a4011cda52c6a0246b491b4aafb | contract |
| docs/architecture/finding-records-beside-reports.md | 25a531358a923a5779f9e3231c113802e4be0e18 | record (accepted, edited by the branch, read as a source; threat model W1 to W10, A1 to A5) |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e | record (accepted, edited by the branch, read as a source) |
| docs/architecture/design/1159-finding-identity-from-report-position.md | a868efe0a6145a098e4b46accf203fb507a841c4 | record (proposed, edited by the branch, read as a source) |

Every identity in the plan's `Inputs` table matches the file or issue it names. The three records the branch edits have no row in the plan, which the plan contract allows for a file the change edits. `wfctl/_review.py`'s `trunk_security_findings` and `trunk_refs` docstrings were read only to confirm that C60's W10 fixture, a clone with no default branch on `origin`, can still resolve a trunk for the commit check. They aren't the change's code.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of eb2244f5c5d0fef10c7e6dcdf304249e5840aa99
- Context: fresh
- Rubric: every part (cross-references 1 - 5, requirement and risk coverage, invariants, expected outcomes, scenario selection, test levels, reuse, failure families, completion criteria; exemption claims not applicable, since none is claimed)

The cross-references hold over all 67 obligations and 60 cases. Every obligation's cases exist, every case's `Shows` cell names existing obligations that list it back, every case a failure family names exists, and `## Assessment` is the first cut heading, after `Completion criteria`. The issue split in the `Obligations` preamble leaves out O66 and O67 (TR-023).

Since the earlier review, the refinement closed TR-003 to TR-021 with O47 to O65 and C38 to C58, and the opt-in decision added O66, O67, C59, and C60. Threat model rows W1 to W10 and A5 each have a case: W1 to W3 and W8 in C9, W4 to W7 in C41, W8 under opt-in in C59, W9 and W10 in C60, and A5 in C59. Spec US3 scenario 5's opt-in half, US3a scenarios 4 and 5, and FR-008e are traced. The earlier disagreement about `_UNTIMED` is gone, since plan.md now says `_UNTIMED unchanged`.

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
- Response: fixed. test-plan.md § Obligations O47 and § Cases C38 refuse slot `c9` with no report, two entries for `c1/1`, and `n: 0`, each naming the entry.

### TR-004 · MAJOR · fixed

- About: FR-002, P10
- Evidence: round 2 found no case feeding a malformed table file.
- Why it matters: a traceback instead of a `✗` line would have passed every listed case.
- Response: fixed. test-plan.md § Obligations O48 and § Cases C39 refuse a missing `disposition`, `n: "1"`, a non-JSON file, and an object instead of a list, each with exit 1, a `✗` line, and no traceback. P10 names C39.

### TR-005 · MAJOR · fixed

- About: contracts/review-findings.md, research.md R9
- Evidence: round 2 found no case for a refused re-record.
- Why it matters: code that truncates `findings.json` before validating would have passed.
- Response: fixed. test-plan.md § Obligations O49 and § Cases C40 check `findings.json` is byte-identical after a refused re-record.

### TR-006 · BLOCKER · fixed

- About: O29, C9, threat model W5 and W7
- Evidence: round 2 found C9 used only `security` group entries and didn't say the refusal names the field.
- Why it matters: a marked `code` entry or an `audit` group's entry would have stored its summary.
- Response: fixed. test-plan.md § Obligations O50 and § Cases C41 refuse a `code` entry with `security: true` and a `summary` (W5) and an `audit` group entry with the `reviewing-security` skill and a `summary` (W7), each naming the field. C42 covers a `same_as` duplicate of a marked entry.

### TR-007 · MAJOR · fixed

- About: O9, C10, FR-016
- Evidence: round 2 found no fixture for a later run that raises the finding again, or a failed or earlier `verify`.
- Why it matters: code that marks any later covering run as verified would have passed C10.
- Response: fixed. test-plan.md § Obligations O52 and § Cases C43 read each of those, and a light `verify`, as unverified.

### TR-008 · MAJOR · fixed

- About: O3, C3, issue #1159 Scope
- Evidence: round 2 found no case accepting a within-run `same_as`.
- Why it matters: code that refuses or miscounts a within-run duplicate would have passed.
- Response: fixed. test-plan.md § Obligations O53 and § Cases C44 record `c2/1` naming `c1/1` in one run, with `raised: 2`, `distinct: 1`, `duplicates: 1`, `repeated: 0`.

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
- Response: fixed. test-plan.md § Obligations O56 and § Cases C47 write `base` and `claude` events with the install's one `content_hash`, which matches research.md R12.

### TR-012 · MAJOR · fixed

- About: Failure families P6, C22
- Evidence: round 2 found P6 marked `no` while two fallbacks exist.
- Why it matters: an install event overriding a run's own bundle would have passed.
- Response: fixed. test-plan.md § Failure families P6 names C48 and C32, and § Obligations O57 and § Cases C48 keep a run's own `method.bundle`.

### TR-013 · MAJOR · fixed

- About: SC-005
- Evidence: round 2 found no obligation for SC-005.
- Why it matters: nothing would have shown each issue's tests pass without the other's code.
- Response: fixed. test-plan.md § Obligations O58 and § Cases C49 revert each issue's commits in a scratch worktree and run the other issue's test files.

### TR-014 · MAJOR · fixed

- About: invariants
- Evidence: round 2 found no obligation showing a run completes and the agent sign-off works with no `findings.json`.
- Why it matters: a change coupling completion to the table would have gone unseen.
- Response: fixed. test-plan.md § Obligations O59 and § Cases C50, including a kept format copy.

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
- Response: fixed. test-plan.md § Completion criteria names `uv run wfctl doctor` and `uv run wfctl check config`, and § Cases C52 and C53 cover FR-018 and FR-021.

### TR-018 · MINOR · fixed

- About: C17 steps (1) and (3), FR-012d, FR-012f, research.md R14
- Evidence: round 2 found C17 named no seeded defect or Approve-with-concern report, and step (3) didn't check the kept copy.
- Why it matters: a walkthrough on a clean diff would have shown nothing about FR-012d.
- Response: fixed. test-plan.md § Cases C17 seeds one correctness and one security defect, runs Step 4 on an Approve report with a concern only in prose, and checks `<slot>.before-format.md` is kept. The format-only comparison is now wfctl's (research.md R14), and C56 covers it.

### TR-019 · BLOCKER · fixed

- About: O29, O43, threat model W4 and W6
- Evidence: round 2 found no case asserting a security entry's stored record has no `commits` key, and no case for W6's `rule`.
- Why it matters: a SHA beside "security finding" in a pushed file is the disclosure the control exists to prevent.
- Response: fixed. test-plan.md § Cases C41 asserts an applied `security` entry has no `commits` key in `findings.json` or `measurement-records.jsonl` (W4), and refuses a `code` entry with `vulnerability: "confirmed"` and a `rule` (W6).

### TR-020 · MAJOR · fixed

- About: O44, C35, research.md R12
- Evidence: round 2 found no case past the 120-second edge, with another version, or with the transcript before the event.
- Why it matters: code matching on time or version alone would have passed C35.
- Response: fixed. test-plan.md § Cases C54 covers 121 seconds after, another version 60 seconds after, and 30 seconds before.

### TR-021 · MAJOR · fixed

- About: O24, C23, C25, P1, FR-012a, research.md R2
- Evidence: round 2 found no case for `3. minor:`, `Nit:`, or a `# Finding` heading with its severity line.
- Why it matters: code dropping the numbered-list branch, or refusing every `# Finding` heading, would have passed.
- Response: fixed. test-plan.md § Cases C55 refuses `3. minor: the name is wrong` and `Nit: rename x`, and records a `# Finding 2` heading followed by `Severity: Low`. P1 names C55.

### TR-022 · MAJOR · open

- About: O66, C59, data-model.md rule 4, research.md R5 and R8, FR-013a
- Evidence: test-plan.md § Cases C59 checks that, with the trunk opted in, an applied `security` entry keeps its summary, ref, rule, and commits, has no `withheld` key, and reads verified. It doesn't check the entry is still a security finding. data-model.md rule 4 says "`security` is written as `true` for every security finding, including one in the security group", and research.md R8 makes `opted_in` a parameter of `withheld_fields` alone. research.md R5's `deferred` refusal and R7's `held` pairing don't depend on the setting, and FR-013a counts security findings separately in measure.
- Why it matters: code that treats an opted-in security entry as an ordinary finding, for example by short-circuiting `is_security_finding` when the trunk opts in, passes C59. That code drops the entry from `findings.security` counts, leaves out `security: true`, accepts a `deferred` security finding, and refuses `held`. The opt-in would then change what measure counts, and not only what the record keeps.
- Response: extend C59 so the stored entry carries `security: true` and measure counts it under `findings.security` (raised and confirmed). Add, under the same opted-in trunk, a `security` entry with disposition `deferred` that's refused, and an `unverified` entry with kind `held` that records.

### TR-023 · MINOR · open

- About: Obligations preamble (the issue split)
- Evidence: test-plan.md § Obligations says #1159's obligations end with "O63 to O65", #1125's end with "O62", O58 checks the split, and O15 and O16 are shared. O66 and O67 are in none of these lists.
- Why it matters: C49 reverts each issue's commits and runs its test files, and a reader using the split to place O66 and O67 can't tell which issue they belong to. plan.md puts C59 and C60 in `tests/test_findings.py`, so they're #1159's.
- Response: add O66 and O67 to #1159's list in the preamble.

### TR-024 · MINOR · open

- About: C45, the note after `Cases` that pins the setting off
- Evidence: test-plan.md § Cases says "C9, C26, C34, C41, and C42 run against a trunk that leaves `file_security_findings` off ... Each fixture sets that explicitly rather than relying on the default." C45 records a `security` entry with `unverified`, evidence kind `issue`, and no `ref`. research.md R7 says "An entry needs a `ref` unless its kind is `none` or `withheld_fields` withholds its `ref`", and R8 withholds nothing when the trunk opts in, so C45's expected outcome holds only with the setting off. C45 isn't in the pinned list.
- Why it matters: C45 then passes by whatever the fixture's trunk defaults to, such as a read refusal (W10), which is a different path from the setting being off. The note's own reason for pinning applies to C45 too.
- Response: add C45 to the list of cases that pin `file_security_findings` off.

## Disagreements

None.

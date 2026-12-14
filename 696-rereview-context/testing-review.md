# Testing review: A brief of earlier review rounds for later reviewers

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 0394f5ed2f16f2f58dd5ec9177ba4f4c0a8446b0 | test plan |
| design.md | 89b71450ebfe36ac05bd887c4e4153b3da55fe35 | design |
| spec.md | 58464253d1a6c730e661ddac45b7da99a2d6dede | requirements |
| plan.md | 9c0ca3968217f23c16e8fc2f7a5eed0be929ca73 | implementation plan |
| research.md | 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17 | decisions |
| data-model.md | d4065dc349b46a3a2833f013ccd89186c623a6f2 | data model |
| quickstart.md | d3dfda2380c01b6cd9f0e05f0ad33f6b70444685 | walkthrough |
| contracts/brief-file.md | ead531427b7aae1219719e7f1635bc8f9e1b715f | contract |
| contracts/review-start-output.md | 5c9cff4ab13767d4586ec0ea757a898c40fd31e9 | contract |
| contracts/dispatch-bullet.md | 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf | contract |
| issue #696 | cde2e27cfc23519edcc75a4b82ca6cdbc6a12f58 | issue |
| docs/architecture/review-brief-from-records.md | e058b1296aeb01dd574fbca96f687baa55d21271 | level-2 record |
| docs/architecture/design/696-brief-written-at-start.md | 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5 | level-3 record |
| docs/architecture/review-covers-unreviewed-commits.md | 24c4b0e1c20ef1fa397c6e861eaf907785b28769 | record |
| docs/architecture/review-round-window.md | 289d7c59e8ba6caecca30db3f1a09892d01a08bb | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 0c74596026df900a580d2b028833ef1647df2a5d
- Context: fresh
- Rubric: all five cross-reference checks, which pass. The other parts ran over
  what changed since the last review (FR-005 and FR-006 as narrowed by
  Clarification Q4, the three refreshed `Inputs` rows, O14, and C26 to C28) and
  over the open findings. Settled decisions weren't reopened.
- Tests opened: the plan's `Implementation` section now names the tests behind
  most of the earlier findings. This review read those tests, and the fan-out
  skill's seventh bullet for TR-002, to check each closure. That goes past the
  `reused` case exception. Nothing was run.

## Findings

### TR-001 · BLOCKER · fixed

- About: FR-011, O11, O16, O24, C15, C23
- Evidence: test-plan.md § Obligations O24 and § Cases C23 show the refusal
  `review start` makes on a broken latest `run.json`. Both are unchanged.
- Why it matters: a start that read the latest run through the lenient reader
  would fail C23.
- Response: fixed by O24, C23, and the restated O16 and C15.

### TR-002 · MAJOR · fixed

- About: O12, C12, P11
- Evidence: test-plan.md § Case evidence, C12, now names
  `test_a_brief_line_above_the_verdict_still_counts` and the test that pins the
  `Brief:` line "above the `Reviewed:` line".
- Why it matters: a `Brief:` line after the verdict would leave the run
  incomplete.
- Response: fixed by those two tests. The first shows `judge` counts a report
  with the line above the verdict and refuses one with it below.

### TR-003 · MAJOR · fixed

- About: O1, O7, C1, C7
- Evidence: test-plan.md § Case evidence, C1, names
  `test_only_a_later_run_prints_the_earlier_line`, and § Finding records names
  `test_recorded_findings_reach_the_next_runs_brief`, which reads the counts
  from the CLI's `earlier` line.
- Why it matters: the line's presence and counts are only visible at the CLI.
- Response: fixed by those two tests. The narrower gap, a start that writes no
  run, is TR-014.

### TR-004 · MAJOR · fixed

- About: O2, O6, SC-001
- Evidence: test-plan.md § Case evidence names
  `test_the_same_inputs_build_the_same_bytes`, and C2's test compares the
  `sha256` field with the hash of `brief.md`'s bytes.
- Why it matters: SC-001 asks for byte-identical brief text.
- Response: fixed by those two tests.

### TR-005 · MAJOR · open

- About: O4, C4, SC-003
- Evidence: test-plan.md § Obligations O4 still says `brief.md` "contains no
  text from the current run's reports", and spec.md SC-003 asks for markers in
  "its own run's reports". § Case evidence says C4 "seeds marker text in run
  001's and run 002's reports". The brief it reads is run 003's, so both markers
  are in earlier runs. A run's brief is written before any of its reports exist.
- Why it matters: the current-run half of O4 can't fail, so the plan reads as
  showing something no case tests.
- Response: say in C4 or `Assumptions` that the current-run half holds because
  `start` writes the brief before any reviewer runs, or restate O4 to cover
  earlier runs' reports only.

### TR-006 · MAJOR · fixed

- About: O5, O23, C5, C22, P3
- Evidence: test-plan.md § Case evidence, C5 and C22, names a recorded run with
  no findings and ten line inputs: ranges, gaps, completion, unreadable runs,
  unrecorded runs, and `0 findings`.
- Why it matters: a recorded-empty run and an unrecorded one could be swapped.
- Response: fixed by those tests. C26 shows the disposition order.

### TR-007 · MAJOR · fixed

- About: O16, C15, P10
- Evidence: test-plan.md § Case evidence, C15, names unparsable JSON, a
  non-object, and an object of the wrong shape.
- Why it matters: a wrong-shaped earlier record could refuse the run.
- Response: fixed by
  `test_earlier_runs_reads_a_broken_record_as_unreadable`, which reads all of
  them as unreadable.

### TR-008 · MINOR · fixed

- About: O8, O9, C8, C9
- Evidence: test-plan.md § Case evidence names the three markers, a missing
  commit object, and an unavailable reviewer.
- Why it matters: a wrong marker or reviewer list would pass.
- Response: fixed by
  `test_a_correcting_commit_is_marked_by_where_it_is_now` and
  `test_an_earlier_run_lists_only_its_expected_reviewers`.

### TR-009 · MINOR · fixed

- About: O12, C12, FR-016
- Evidence: test-plan.md § Case evidence, C12, lists the FR-016 test as
  `reused` and says C12 pins the three `Brief:` values.
- Why it matters: the invariant relied on a test the plan didn't name.
- Response: fixed by those two rows. The named test exists.

### TR-010 · MINOR · open

- About: SC-005
- Evidence: spec.md SC-005 still has no row in test-plan.md § Obligations. Only
  `Assumptions` explains it. C3's comparison is now stated under
  § Case evidence, which closes the other half of this finding.
- Why it matters: a reader of the obligations table can't see that SC-005 is
  deliberately unshown.
- Response: add a `withdrawn` row for SC-005, with #1038's replay as the reason.

### TR-011 · MINOR · fixed

- About: O24, C23
- Evidence: test-plan.md § Case evidence, C23, names unparsable JSON, a JSON
  array, and an object with no `head`.
- Why it matters: a lenient read of the latest run would pass.
- Response: fixed by `test_a_broken_latest_run_still_refuses_the_start`.

### TR-012 · MINOR · open

- About: O19, FR-006
- Evidence: test-plan.md § Obligations O19 says a commit reads `no recorded
  finding` "when any earlier run's findings are unrecorded, and the commit list
  is one fixed line when no earlier run's findings were recorded", so it gives
  two outcomes for the none-recorded input. spec.md FR-006 now also gives `no
  recorded finding` when "a run was partial, or a finding's commits were
  withheld", which O19 omits. The tests behind C18, C27, and C28 show all of
  these.
- Why it matters: the obligation states a narrower rule than the one the tests
  hold, so a later edit could drop an assertion and still match O19.
- Response: restate O19 as FR-006 does, with "some, but not all" for unrecorded
  runs, and the partial and withheld cases.

### TR-013 · MAJOR · open

- About: O14, FR-005, C27
- Evidence: spec.md FR-005 says the brief "MUST print no summary, rule, or
  evidence of a security finding, or of a finding linked to one, even when the
  trunk lets the record keep them". test-plan.md § Obligations O14 says only
  "Withheld values read as withheld", and C27 uses a record that already
  withholds them. No obligation states the opted-in or linked-finding rule. The
  two tests that show it appear only under § Finding records, listed against O4,
  whose outcome is about report text.
- Why it matters: every case in the `Cases` table could pass with a brief that
  prints an opted-in security summary. The post-code review grades obligations,
  so removing those two tests would leave no obligation unresolved.
- Response: add an obligation for that FR-005 sentence, with
  `test_an_opted_in_security_findings_text_stays_out_of_the_brief` and
  `test_a_finding_linked_to_a_security_finding_is_withheld_too` as its cases.
  Both tests exist, so no new test is needed.

### TR-014 · MINOR · open

- About: O1, FR-001, C1
- Evidence: contracts/review-start-output.md says "A run that's up to date, or
  covered by a sign-off, writes no run, so it prints no `earlier` line".
  test-plan.md has no obligation or case for it.
  `test_only_a_later_run_prints_the_earlier_line` says so in its docstring but
  runs only a first and a second start.
- Why it matters: a CLI that printed the line on a start that wrote no run would
  pass every case.
- Response: extend that test with an up-to-date start, or drop the claim from its
  docstring and record the path as unshown.

## Disagreements

None that is a gap. test-plan.md § Escalations still holds E1 and says every
earlier run reads as unrecorded until #1159. The `answered:` line and O14
supersede that text, and no obligation depends on it.

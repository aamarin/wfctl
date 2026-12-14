# Test plan: A brief of earlier review rounds for later reviewers

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 89b71450ebfe36ac05bd887c4e4153b3da55fe35 |
| spec.md | 58464253d1a6c730e661ddac45b7da99a2d6dede |
| plan.md | 9c0ca3968217f23c16e8fc2f7a5eed0be929ca73 |
| research.md | 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17 |
| data-model.md | d4065dc349b46a3a2833f013ccd89186c623a6f2 |
| quickstart.md | d3dfda2380c01b6cd9f0e05f0ad33f6b70444685 |
| contracts/brief-file.md | ead531427b7aae1219719e7f1635bc8f9e1b715f |
| contracts/review-start-output.md | 5c9cff4ab13767d4586ec0ea757a898c40fd31e9 |
| contracts/dispatch-bullet.md | 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf |
| issue #696 | cde2e27cfc23519edcc75a4b82ca6cdbc6a12f58 |
| docs/architecture/review-brief-from-records.md | e058b1296aeb01dd574fbca96f687baa55d21271 |
| docs/architecture/design/696-brief-written-at-start.md | 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5 |
| docs/architecture/review-covers-unreviewed-commits.md | 24c4b0e1c20ef1fa397c6e861eaf907785b28769 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/review-round-window.md | 289d7c59e8ba6caecca30db3f1a09892d01a08bb |

## Policy

`docs/architecture/testing-policy.md` applies. This change alters behavior, so each new case below commits its failing test before the code that makes it pass. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; design.md, Level 1 (first run) | A group's first run on a branch writes no `brief.md`, no `brief` field in `run.json`, and no `earlier` line | unit | planned | C1 |
| O2 | FR-002, FR-003; review-brief-from-records.md, Decision; 696-brief-written-at-start.md, Decision | A run after a group's first writes `brief.md` in its run folder, and `run.json` carries a `brief` field naming the file, its content hash, the earlier runs it drew on, and whether each one's findings were recorded | unit | planned | C2 |
| O3 | FR-009; review-brief-from-records.md, Decision and Consequences | A run's `commits` and `reviewers` in `run.json` are identical whether or not a brief is written | unit | planned | C3 |
| O4 | FR-008; review-brief-from-records.md, Decision and Consequences | `brief.md` contains no text from the current run's reports and no raw report text from an earlier run | unit | planned | C4 |
| O5 | FR-007; review-brief-from-records.md, Decision; design.md, Level 1 | An earlier run with no finding record reads as "unrecorded" in `brief.md` and on the `earlier` line, never as zero findings | unit | planned | C5 |
| O6 | FR-010; 696-brief-written-at-start.md, Decision and Verification | `brief.md` is not rewritten after the run starts: a disposition recorded after `review start` leaves its bytes unchanged, and the next run's brief carries the disposition | unit | planned | C6 |
| O7 | FR-012; spec US2 scenario 1 | The `earlier` line names the earlier runs and counts findings by disposition, and those counts agree with the findings `brief.md` lists | integration | planned | C7 |
| O8 | FR-004; spec US1 scenario 3 | An earlier run that never completed is marked as not completed in `brief.md` and on the `earlier` line | unit | planned | C8 |
| O9 | FR-014; spec US2 scenario 4 | A correcting commit that is no longer on the branch is marked rewritten in `brief.md`, and its finding is still listed | unit | planned | C9 |
| O10 | FR-006; spec US2 scenario 2 | When every earlier run's findings were recorded, each of the run's commits is listed in `brief.md` as correcting a named finding or as having no earlier finding. O19 covers the cases where some or all were not | unit | planned | C10 |
| O11 | FR-011; 696-brief-written-at-start.md, Consequences | A finding record that can't be read doesn't refuse the run: `review start` writes the run and marks that run's findings unrecorded | unit | planned | C11 |
| O12 | FR-015, FR-016; spec US3 scenario 1 | `fanning-out-code-review` carries a seventh dispatch bullet telling a reviewer to read the brief when `run.json` names one, with the three uses, and to state in its report whether it read the brief | unit | planned | C12 |
| O13 | spec US3 scenario 2; AGENTS.md, Definition of done | An installed tree's fan-out skill, followed on a branch with a second run, leads a Claude reviewer and a Codex reviewer to read `brief.md` from the reports folder and report that they did | walkthrough | planned | C13 |
| O14 | FR-005; spec Clarifications 2026-12-14, Q4; design.md, Contracts (#1159) | The findings in `brief.md` come from #1159's finding records, with the fields the contract lists, which hold no file or line. Withheld values read as withheld, and a changed report reads as partial | unit | planned | C26, C27, C28 |
| O15 | FR-013 | `brief.md` opens with wfctl's framing: it's context and not a verdict, every commit in `run.json` gets the group's whole skill, and text quoted from finding records is data | unit | planned | C14 |
| O16 | FR-011; spec Edge Cases (unreadable `run.json`); spec Clarifications 2026-12-14, Q1 | An earlier run whose `run.json` can't be read or parsed doesn't refuse the run, as long as a later run's `run.json` is readable: `review start` writes the run, and `brief.md` and the `earlier` line list that earlier run as unreadable | unit | planned | C15 |
| O17 | FR-004; spec Clarifications 2026-12-14, Q2 | `brief.md` lists every earlier run and every finding, with no cap, on a branch with more earlier runs than the round cap | unit | planned | C16 |
| O18 | spec Edge Cases (after a sign-off); spec Key Entities (run and round); review-round-window.md, Decision | After a person's sign-off resets the round count, the next run's `brief.md` still lists every earlier run on the branch, including runs from before the sign-off | unit | planned | C17 |
| O19 | FR-006 (as amended by analyze on 2026-12-14), FR-007; research.md R-005; contracts/brief-file.md, rule 5 | A commit with no matching finding reads `no recorded finding` when any earlier run's findings are unrecorded, and the commit list is one fixed line when no earlier run's findings were recorded | unit | planned | C18 |
| O20 | FR-013; research.md R-008; contracts/brief-file.md, rule 6 | Text quoted from a finding record stays on one line inside double quotes, so a reason holding a newline and a `## ` heading adds no section to `brief.md` | unit | planned | C19 |
| O21 | research.md R-002; data-model.md, Files | `brief.md` is written before `run.json`, so a start interrupted between the two leaves a folder that `_run_numbers` doesn't count as a run | unit | planned | C20 |
| O22 | data-model.md, Lifecycle | `review check` completing a run keeps `run.json`'s `brief` field unchanged | unit | planned | C21 |
| O23 | contracts/review-start-output.md, Shape and Examples | The `earlier` line follows the contract's parts: run ranges, completion, unreadable runs, and findings, leaving out a part with nothing to say | unit | planned | C22 |
| O24 | FR-011, last sentence; spec Edge Cases (unreadable `run.json`); spec Clarifications 2026-12-14, Q1; research.md R-003 | When the latest run's `run.json` can't be parsed, `review start` raises `ReviewError` as it does today, and writes no new run folder and no `brief.md` | unit | planned | C23 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_review.py::new: a first run writes no brief and no brief field | O1 | |
| C2 | tests/test_review.py::new: a second run writes brief.md and a brief field naming its hash and the earlier runs | O2 | yes |
| C3 | tests/test_review.py::new: a run's commits and reviewers are the same with and without a brief | O3 | yes |
| C4 | tests/test_review.py::new: the brief carries no text from this run's reports or an earlier run's raw reports | O4 | yes |
| C5 | tests/test_brief.py::new: an earlier run with no finding record reads as unrecorded, not zero | O5 | yes |
| C6 | tests/test_review.py::new: a disposition recorded after start leaves the brief unchanged and reaches the next run's brief | O6 | yes |
| C7 | tests/test_review_cli.py::new: the earlier line's disposition counts match the findings in the brief | O7 | yes |
| C8 | tests/test_brief.py::new: an earlier run that never completed is marked not completed | O8 | yes |
| C9 | tests/test_review.py::new: a correcting commit dropped by a rebase is marked rewritten | O9 | yes |
| C10 | tests/test_brief.py::new: each of the run's commits is listed as correcting a finding or as having none | O10 | yes |
| C11 | tests/test_review.py::new: an unreadable finding record still starts the run, with findings unrecorded | O11 | yes |
| C12 | tests/test_review_fanout_skill.py::new: the dispatch bullets include reading the brief and reporting it | O12 | yes |
| C13 | walkthrough: install-skills, start a second code run, dispatch one Claude and one Codex reviewer by the skill, read both reports | O13 | |
| C14 | tests/test_brief.py::new: the brief opens with wfctl's framing and quotes finding text under it | O15 | yes |
| C15 | tests/test_review.py::new: an unreadable run.json in run 001, with a readable run 002 on disk, still starts run 003 and lists run 001 as unreadable | O16 | yes |
| C16 | tests/test_brief.py::new: a brief after more runs than the round cap lists every earlier run and finding | O17 | yes |
| C17 | tests/test_review.py::new: a brief after a sign-off lists the runs from before it | O18 | yes |
| C18 | tests/test_brief.py::new: commits read no recorded finding beside an unrecorded run, and one fixed line when no run was recorded | O19 | yes |
| C19 | tests/test_brief.py::new: a reason with a newline and a heading stays one quoted line | O20 | yes |
| C20 | tests/test_review.py::new: a start that stops after brief.md leaves no run behind | O21 | yes |
| C21 | tests/test_review.py::new: completing a run keeps its brief field | O22 | yes |
| C22 | tests/test_brief.py::new: the earlier line for each contract example | O23 | yes |
| C23 | tests/test_review.py::new: an unparsable run.json in the latest run still refuses the start and writes no run folder or brief | O24 | |
| C26 | tests/test_brief_records.py::test_recorded_findings_reach_the_next_runs_brief | O14 | yes |
| C27 | tests/test_brief_records.py::test_a_security_findings_withheld_details_stay_withheld | O14 | yes |
| C28 | tests/test_brief_records.py::test_a_report_changed_after_recording_makes_the_findings_partial | O14 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4: the exclusion check uses distinctive marker strings in reports and asserts none appears, rather than matching a pattern. C19: a reason shaped like a heading can't pass as wfctl's own text |
| P2 silence reads as success | C5, C11, C15 |
| P3 a presence or count stands in for the condition | C5: a run folder with no finding record must not count as zero findings. C18: a commit beside an unrecorded run must not read as having no earlier finding |
| P4 two components compute the same fact and disagree | C7, C21: `check` rewrites `run.json` and must carry the `brief` field `start` wrote |
| P5 a gate trusts an input the gated actor can change | C3, C14: the brief gates nothing, and coverage stays computed from git, which C3 pins |
| P6 a fallback inherits state that belongs to something else | no: the only fallback is "unrecorded", which reads no other run's state |
| P7 a shipped step can't be invoked by the agent told to run it | C13 |
| P8 a second host behaves like the first | C13: a Codex reviewer under a read-only sandbox reads the reports folder |
| P9 an install leaves state behind | no: the change adds no installed state beyond the skill's text, which install already replaces whole |
| P10 a hand-edited or wrong value crashes code that promises not to | C11, C15, C20 |
| P11 a skill's instructions contradict the environment | C12, C13 |

## Escalations

- E1  #1159's finding record has no format yet, so no source states the exact fields or where they live. Decides: maintainer, with #1159's owner. Held: the brief's run history ships against the run records, and the findings part is written against the contract in design.md once #1159 agrees it. Until then, every earlier run's findings read as unrecorded (O5).

## Assumptions

- #1159's records can be read from the branch's state dir at `review start` without a network call.
- A Codex reviewer under `codex exec --sandbox read-only` can read files in the reports folder, as it reads `run.json` today.
- The brief lowers a later round's input tokens. No case shows it, since `wfctl measure` can't attribute input tokens per reviewer. #1038's replay protocol measures it.

## Completion criteria

Every `planned` case passes, each case marked `yes` under `Fails before` was seen failing first, C13's walkthrough ran on an installed tree, and E1 is answered or deferred by the maintainer.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) No case shows a report carrying the `Brief:` line still counts under `judge`, which needs the verdict last.
- TR-003 (MAJOR) O1's "no `earlier` line" and the up-to-date path sit below the CLI, and C7 has no way to reach recorded findings.
- TR-004 (MAJOR) The `sha256` field and byte-identical output (SC-001, contract rule 8) have no case.
- TR-005 (MAJOR) C4 can't seed the current run's reports, so half of O4 can't fail.
- TR-006 (MAJOR) A run recorded with no findings is never shown, and C22 skips most of the line contract's parts.
- TR-007 (MAJOR) C15 covers unparsable JSON only, not a parseable `run.json` of the wrong shape.
- TR-008 (MINOR) The `(in this run)` and `(earlier)` markers, a missing commit object, and an unavailable reviewer have no case.
- TR-009 (MINOR) FR-016 relies on an existing fan-out test the plan doesn't name, and C12 doesn't pin the three `Brief:` values.
- TR-010 (MINOR) SC-005 has no row, and C3 doesn't say what "without a brief" compares against.
- TR-011 (MINOR) C23 triggers the latest-run refusal with unparsable JSON only, not a non-object or a missing `head`.
- TR-012 (MINOR) O19 gives two outcomes for the none-recorded input, and C18 doesn't pin the fixed sentence or say how unreadable and empty-recorded runs count.

Reviewed: test-plan.md (planned part) 0c74596026df900a580d2b028833ef1647df2a5d on 2026-12-14T13:26Z

## Open clarifications

- C7 answered: maintainer: accepted as a branch-specific exception to the test-first rule, on the fault results F3 and F4. The case came after its code and doesn't meet the test-first rule (the #696 session, 2026-12-14)
- C8 answered: maintainer: accepted as a branch-specific exception to the test-first rule, on the fault result F6. The case came after its code and doesn't meet the test-first rule (the #696 session, 2026-12-14)
- C11 answered: maintainer: accepted as a branch-specific exception to the test-first rule, on the fault results F1 and F2. The case came after its code and doesn't meet the test-first rule (the #696 session, 2026-12-14)

- E1 answered: maintainer: #1159's merged record format is the source, and FR-005 excludes file and line (the #696 session, 2026-12-14)

## Implementation

Coverage: branch, `pytest --cov=wfctl --cov-branch` on tests/test_brief.py, tests/test_review.py, tests/test_review_cli.py, and tests/test_review_fanout_skill.py, read against `git diff -U0 73cc47e7..HEAD -- wfctl/`. `wfctl/evidence/_brief.py` is at 100% of its lines and branches. In `wfctl/_review.py`, the changed lines left one branch untaken, listed under Gaps.

Failing commits: 093aaaee (User Story 1 tests), 18741b5b (User Story 2 tests), b4e0e5bf (fixes two of those tests before their code), and 5c3137ca (User Story 3 tests). Each failure line below comes from replaying that commit's tree from `git archive`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_review.py::test_a_first_run_writes_no_brief | can't fail before: shows behavior the change keeps, and passed at 093aaaee; passes at 9d49cb45 |
| C1 | tests/test_review_cli.py::test_only_a_later_run_prints_the_earlier_line, for O1 and O2 | failed at 093aaaee: `AssertionError: assert 's1 claude' == 'earlier: run...ed · brief.md'`; the first run's output has no `earlier` line; passes at 9d49cb45 |
| C2 | tests/test_review.py::test_a_second_run_writes_the_brief_and_records_its_hash | failed at 093aaaee: `AssertionError: assert None == {'file': 'brief.md', 'sha256': ..., 'runs': [{'run': 1, 'findings': 'unrecorded'}]}`; passes at 9d49cb45 |
| C3 | tests/test_review.py::test_the_brief_leaves_a_runs_commits_and_reviewers_as_they_were | failed at 093aaaee: `AssertionError: assert 'brief' in {'group': 'security', 'run': 2, ...}`; compares against the range `commit_range` computes and run 001's reviewers [TR-010]; passes at 9d49cb45 |
| C4 | tests/test_review.py::test_the_brief_carries_no_text_from_any_report | failed at 093aaaee: `AssertionError: assert ''`; seeds marker text in run 001's and run 002's reports [TR-005]; passes at 9d49cb45 |
| C5 | tests/test_brief.py::test_an_unrecorded_run_never_reads_as_having_no_findings | failed at 093aaaee: `AssertionError: assert [] == ['- run 001 ·... no findings']`; also shows a run recorded with no findings [TR-006]; passes at 9d49cb45 |
| C6 | tests/test_review.py::test_a_disposition_recorded_mid_round_reaches_the_next_brief | failed at 18741b5b: `assert '- F-0001 · run 001 · x.py · nit · rejected' in "# Earlier rounds of security..."`; passes at 9d49cb45 |
| C6 | tests/test_review.py::test_the_brief_is_not_rewritten_once_its_run_has_started, for O6 | failed at 093aaaee: `assert (None is not None)`; passes at 9d49cb45 |
| C7 | tests/test_brief.py::test_the_earlier_line_counts_the_dispositions_the_brief_lists | failed at 18741b5b: `AssertionError: assert [] == ['applied', '...', 'rejected']`; a unit test on the builder, which builds the line the CLI prints; passes at 9d49cb45 |
| C7 | tests/test_review.py::test_the_earlier_line_counts_what_the_written_brief_lists | failed before 49790167: `assert '3 findings (2 applied, 1 rejected)' in 'runs 001-002 · none completed · findings unrecorded · brief.md'`; runs `start` with a stub reader rather than the CLI, since the CLI passes no reader until #1159 [TR-003]; came after its code; escalated: the testing policy asks for a failing commit and grants no exemption for a late case. Decides: maintainer; detects the regression: `wfctl fault run` at 18df4c58 killed F3 (`_counts` counts each disposition once) and F4 (the line counts distinct dispositions); passes at 9d49cb45 |
| C8 | tests/test_brief.py::test_runs_lists_every_earlier_run_with_no_cap | failed at 093aaaee: `AssertionError: assert [] == ['- run 001 ·...mpleted', ...]`; alternate runs are not completed; passes at 9d49cb45 |
| C8 | tests/test_review.py::test_an_earlier_run_lists_only_its_expected_reviewers, for O8 [TR-008] | no failure about the behavior before ad2b9cb3: `IndexError: list index out of range`, since the `earlier_runs` stub returned no runs; came after its code; escalated: the replay fails on a missing value rather than an assertion, and the testing policy grants no exemption for a late case. Decides: maintainer; detects the regression despite the replay: `wfctl fault run` at 18df4c58 killed F6 (`earlier_runs` lists an unavailable reviewer), and no other review test does; passes at 9d49cb45 |
| C8 | tests/test_review.py::test_a_brief_after_a_sign_off_lists_the_runs_before_it, for O8 | reused, unchanged (C17's test). It reads each earlier run's completion from its `run.json` through `start`, which the builder tests above don't, since they pass `completed` in directly. `wfctl fault run` at 18df4c58 killed F7, a fault that marks every earlier run completed; F5, the same fault against only the C7, C8, and C11 tests, survived. Passes at 18df4c58 |
| C8 | tests/test_review_cli.py::test_only_a_later_run_prints_the_earlier_line, for O8 | reused, unchanged (C1's test). Its `none completed` line comes from run 001's `run.json` through the CLI, and F7 killed it too. Passes at 18df4c58 |
| C9 | tests/test_review.py::test_a_correcting_commit_is_marked_by_where_it_is_now | failed at b4e0e5bf: `assert '  corrected by 3e20a36 (in this run), 4312be5 (earlier), a849217 (rewritten), fffffff (rewritten)' in [...]`; covers all three markers and a SHA with no object [TR-008]. Committed at 18741b5b with run 001 left incomplete, which put the earlier fix in this run, and b4e0e5bf completed run 001 before the code; passes at 9d49cb45 |
| C10 | tests/test_brief.py::test_each_commit_is_marked_by_the_finding_it_corrects | failed at 18741b5b: `AssertionError: assert ['- aaaaaaa ·...lier finding'] == ['- aaaaaaa ·...lier finding']`; passes at 9d49cb45 |
| C11 | tests/test_review.py::test_a_reader_that_fails_reads_as_unrecorded | failed before ad2b9cb3: `AssertionError: assert None is not None`; it passed at 18741b5b, its own commit, since `start` then ignored the reader and every run already read unrecorded; came after the code that makes it pass; escalated: the testing policy asks for a failing commit and grants no exemption for a late case. Decides: maintainer; detects the regression: `wfctl fault run` at 18df4c58 killed F1 (a reader that raises stops `start`) and F2 (a reader that raises reads as zero findings); passes at 9d49cb45 |
| C12 | tests/test_review_fanout_skill.py::test_the_dispatch_list_sends_each_reviewer_to_the_brief | failed at 5c3137ca: `AssertionError: ['', "Read the group's skill by its path and follow it,** ..."]`; pins the three `Brief:` values [TR-009]; passes at 9d49cb45 |
| C12 | tests/test_review_fanout_skill.py::test_every_count_of_the_dispatch_instructions_says_seven | failed at 5c3137ca: `assert 'Every dispatch instruction carries these seven:' in "---\nname: fanning-out-code-review..."`; passes at 9d49cb45 |
| C12 | tests/test_review_fanout_skill.py::test_the_skill_launches_one_reviewer_per_id_with_only_the_reports_folder, for FR-016 [TR-009] | reused, unchanged; passes at 9d49cb45 |
| C12 | tests/test_review_fanout_skill.py::test_the_dispatch_list_requires_the_coverage_the_clean_row_reproduces | reused, unchanged; it checks the lead-in's count against the bullets, which is why the seventh bullet's bold lead fits on one line; passes at 9d49cb45 |
| C12 | tests/test_review.py::test_a_brief_line_above_the_verdict_still_counts, for O12 [TR-002] | can't fail before: pins `judge` as it is, a `Brief:` line above the verdict counts and one after it doesn't; passes at 9d49cb45 |
| C13 | walkthrough | ran at a316b78b in a throwaway clone with its own bare origin and `WFCTL_STATE_DIR`, so it used none of this branch's review rounds and wrote no note to the real remote. Installed with `uv run wfctl install-skills --agent claude` only, not first from the trial snapshot. Run 001 printed no `earlier` line and its folder held only `run.json`. Run 002 printed `earlier: run 001 · none completed · findings unrecorded · brief.md`, and the brief's `sha256` (ff438cfd…) matched `sha256sum brief.md`. Claude reviewer c1: `Brief: read` above `Reviewed: d798cd5…`, `Verdict: Approve`. Codex reviewer c3 under `codex exec --sandbox read-only`: read `brief.md`, and its report has `Brief: read` above `Reviewed: d798cd5…`, `Verdict: Request changes`. The sandbox refused its write to `c3.md`, so it printed the report into its transcript, and its final stdout held only a two-line summary |
| C14 | tests/test_brief.py::test_the_brief_opens_with_a_heading_and_the_fixed_framing | failed at 093aaaee: `assert False`; passes at 9d49cb45 |
| C14 | tests/test_brief.py::test_a_brief_with_no_branch_names_the_group_alone, for O15 | failed at 093aaaee: `AssertionError: assert '' == '# Earlier rounds of code'`; passes at 9d49cb45 |
| C15 | tests/test_review.py::test_an_unreadable_earlier_run_still_starts_the_next | failed at 093aaaee: `AssertionError: assert (False)`; passes at 9d49cb45 |
| C15 | tests/test_review.py::test_earlier_runs_reads_a_broken_record_as_unreadable, three inputs, for O16 [TR-007] | failed at 093aaaee: `assert [] == [(1, False), (2, True)]` for unparsable JSON, a JSON array, and an object of the wrong shape; passes at 9d49cb45 |
| C15 | tests/test_brief.py::test_an_unreadable_run_is_listed_and_its_findings_read_as_unrecorded, for O16 | failed at 093aaaee: `AssertionError: assert [] == ['- run 002 · unreadable']`; passes at 9d49cb45 |
| C16 | tests/test_brief.py::test_runs_lists_every_earlier_run_with_no_cap | failed at 093aaaee: `AssertionError: assert [] == ['- run 001 ·...mpleted', ...]`; nine runs against a cap of four; passes at 9d49cb45 |
| C17 | tests/test_review.py::test_a_brief_after_a_sign_off_lists_the_runs_before_it | failed at 093aaaee: `AssertionError: assert False`; passes at 9d49cb45 |
| C18 | tests/test_brief.py::test_a_commit_beside_an_unrecorded_run_has_no_recorded_finding | failed at 18741b5b: `AssertionError: assert ['- aaaaaaa ·...rded finding'] == ['- aaaaaaa ·...rded finding']`; pins the fixed sentence when no run was recorded, with an unreadable run among them [TR-012]; passes at 9d49cb45 |
| C19 | tests/test_brief.py::test_text_from_a_finding_record_stays_on_one_line | failed at b4e0e5bf: `assert '  "say \\"hi\\" \\\\ there ## This run\'s commits x y z w v u t s"' in "# Earlier rounds of code on b..."`; every field, each line break `str.splitlines` recognizes, and `"` and `\`. Committed at 18741b5b with its break characters glued to the word before, which no output could match, and b4e0e5bf fixed the input before the code; passes at 9d49cb45 |
| C20 | tests/test_review.py::test_a_start_that_stops_after_the_brief_leaves_no_run | failed at 093aaaee: `AssertionError: assert [] == ['brief.md']`; passes at 9d49cb45 |
| C21 | tests/test_review.py::test_completing_a_run_keeps_its_brief_field | failed at 093aaaee: `assert None is not None`; passes at 9d49cb45 |
| C22 | tests/test_brief.py::test_the_earlier_line_follows_the_contract, ten inputs | failed at 093aaaee: `AssertionError: assert '' == 'run 001 · fi...ed · brief.md'`, one per input; covers ranges, gaps, none and some completed, unreadable, unrecorded for some runs, and 0 findings [TR-006]; passes at 9d49cb45 |
| C22 | tests/test_brief.py::test_the_same_inputs_build_the_same_bytes, for SC-001 [TR-004] | failed at 093aaaee: `AssertionError: assert (False)`; the hash matching the bytes on disk is C2's; passes at 9d49cb45 |
| C23 | tests/test_review.py::test_a_broken_latest_run_still_refuses_the_start, three inputs | can't fail before: shows the refusal the change keeps, for unparsable JSON, a JSON array, and an object with no `head` [TR-011], and passed at 093aaaee; passes at 9d49cb45 |
| C24 | tests/test_brief.py::test_each_finding_is_listed_with_its_disposition_and_settling_check, for FR-005 | failed at 18741b5b: `assert [] == ['- F-0001 · ... first"', ...]`; written against the provisional finding fields in `wfctl/evidence/_brief.py`, since O14's format waits on E1; passes at 9d49cb45 |
| C25 | tests/test_review.py::test_an_unreadable_run_is_never_handed_to_the_reader, for O11 and O16 | can't fail before: the gap analysis added it after the code was committed; passes at 9d49cb45 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_review.py:1184, the branch in `_with_findings` where an earlier run is unreadable and a reader is passed | supplemental case C25 |

### Review fixes

The review panels found defects in C19's one-line rule, C9's correcting-commit markers, and C2's hash, and each fix came with a test committed before it. They're supplemental cases, so none changes the planned part. Each test failed at its own commit on an assertion, and every one of them passes at fce03be1.

| Test | Fixes | Failed at |
| --- | --- | --- |
| tests/test_brief.py::test_a_reviewer_id_from_an_earlier_run_stays_on_one_line | C19, reviewer ids | 64d3627a |
| tests/test_review.py::test_a_correcting_commit_that_reads_as_an_option_is_rewritten | C9, a value starting with `-` never reaches git | 64d3627a |
| tests/test_brief.py::test_no_field_of_a_finding_record_leaves_its_line | C19, correcting commits and the `earlier` line's dispositions | 694cc879 |
| tests/test_brief.py::test_an_abbreviated_correcting_commit_names_the_commit_it_abbreviates | C9 and C10, a short SHA matches its full commit | 694cc879 |
| tests/test_brief.py::test_a_finding_names_its_issue_before_the_commits_that_correct_it | C24, the contract's line order | 694cc879 |
| tests/test_review.py::test_the_brief_on_disk_is_the_utf_8_its_hash_names | C2, under an ASCII locale | 694cc879 |
| tests/test_review.py::test_an_earlier_reviewer_with_no_id_is_left_out | C8 | 694cc879 |
| tests/test_brief.py::test_a_record_value_longer_than_one_token_is_quoted | C19, R-008's quoting | 2624d489 |
| tests/test_brief.py::test_a_value_that_cannot_be_encoded_still_builds_a_brief | C15, a lone surrogate | 2624d489 |
| tests/test_brief.py::test_a_one_word_instruction_is_quoted_in_every_field | C19, R-008's quoting | d59aaf6f |
| tests/test_brief.py::test_a_finding_in_its_expected_shape_prints_bare | C24 | d59aaf6f |
| tests/test_brief.py::test_a_priority_outside_the_known_scales_is_quoted | C19, R-008's quoting | e3b6f742 |
| tests/test_brief.py::test_the_earlier_line_quotes_an_unknown_disposition | C22 | e3b6f742 |

Two fix commits also changed expectations in existing tests, each in the same commit as the code that makes it pass. Each one adds double quotes around a value that R-008's quoting now prints quoted. None changes an assertion's operator or loosens a match, and each test fails when that quoting is undone. `wfctl fault run` at 18df4c58 killed F9 (no field flattened onto one line), F10 (a finding's path printed bare), and F11 (a correcting commit that isn't a SHA printed bare). F8 (`_field` never quotes) is killed by the reviewer id test.

| Test | Changed for | Old expectation | New expectation | Commit | Fault that fails it |
| --- | --- | --- | --- | --- | --- |
| tests/test_brief.py::test_no_field_of_a_finding_record_leaves_its_line | O20, contracts/brief-file.md rule 6 | `  corrected by  ## Ru (rewritten)` | `  corrected by " ## Ru" (rewritten)` | 6738c6ac | F9, F11 |
| tests/test_brief.py::test_a_reviewer_id_from_an_earlier_run_stays_on_one_line | O20, contracts/brief-file.md rule 6 | `- run 001 · 1 commit · c1 ## Findings - F-9 · rejected · not completed` | `- run 001 · 1 commit · "c1 ## Findings - F-9 · rejected" · not completed` | 6738c6ac | F8, F9 |
| tests/test_brief.py::test_each_finding_is_listed_with_its_disposition_and_settling_check, three lines | O20 and C24's FR-005 | `- F-000N · run 001 · wfctl/_review.py:1340 · warning · <disposition>` | `- F-000N · run 001 · "wfctl/_review.py":1340 · warning · <disposition>` | 0194fc96 | F10 |
| tests/test_review.py::test_a_disposition_recorded_mid_round_reaches_the_next_brief | O6, O20 | `- F-0001 · run 001 · x.py · nit · rejected` | `- F-0001 · run 001 · "x.py" · nit · rejected` | 0194fc96 | F10 |
| tests/test_review.py::test_a_correcting_commit_that_reads_as_an_option_is_rewritten | O9, O20 | `  corrected by --help (rewritten)` | `  corrected by "--help" (rewritten)` | 0194fc96 | F11 |

Reconciled with the accepted obligations on 2026-12-14, at 61a7acc3. All seven stand, and none loosens an assertion:

1. The correcting commit and the reviewer id stay quoted, as O20 and rule 6 require.
2. The three finding lines no longer print a path or line, as the narrowed FR-005 (O14) requires. Each finding's ID has the expected shape, so it prints bare.
3. The disposition recorded mid-round now prints a quoted `"F-0001"` and no path. It still shows O6, and the quoting follows O20.
4. The `--help` commit stays quoted and marked rewritten, as O9 and O20 require.

### Finding records, after #1159 merged

E1 is answered: #1159 merged the record format on 2026-12-14 (`1159-finding-records/contracts/finding-records.md`), and O14 is tested below. Each test runs `review start` against records `review findings` wrote. All are in tests/test_brief_records.py and were committed at c2713bdd, before the code at 437a80e1.

| Obligation | Test | Failed at c2713bdd |
| --- | --- | --- |
| O14 | test_recorded_findings_reach_the_next_runs_brief | yes |
| O14, withheld | test_a_security_findings_withheld_details_stay_withheld | yes |
| O14, partial | test_a_report_changed_after_recording_makes_the_findings_partial | yes |
| O5, missing or unreadable | test_findings_that_cannot_be_read_are_unrecorded, six inputs | no: every run read unrecorded before the reader |
| O4, opted in | test_an_opted_in_security_findings_text_stays_out_of_the_brief | no: nothing was printed before the reader |
| O4, linked | test_a_finding_linked_to_a_security_finding_is_withheld_too | no: nothing was printed before the reader |

Two later fixes, both supplemental:

| Test | Fixes | Failed at |
| --- | --- | --- |
| test_findings_that_cannot_be_read_are_unrecorded, `entries` not a list | O5, FR-007 | a09bc5f4 |
| test_a_security_finding_never_corrected_claims_no_withheld_commit | O14 | seen failing, then committed with its fix in 43accce4; came with its code, so the testing policy needs the maintainer's exception. Decides: maintainer |

Changed expectations: the unit tests in tests/test_brief.py and tests/test_review.py moved from the guessed fields (path, line, priority, reason, issue) to the record's fields, so their expected lines changed with contracts/brief-file.md. This includes the seven expected values that had gained quotes for O20 after plan review: rule 6 still quotes any value outside its field's shape, and O20's cases assert that for every field the record carries.

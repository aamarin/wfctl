# Phase 3: the change against the phase 1 obligations, after code

Start: Wed Dec  9 15:41:56 UTC 2026
End: Wed Dec  9 15:46:27 UTC 2026

Inputs: R1-A/phase3/commits.txt (22 commits, d2e233bb back to 56e1f285) and R1-A/phase3/diff-base-to-first-review-head.diff (17 files). The method is method/post-code-rubric.md. I ran nothing, so every claim that a test fails or passes is **not replayed**.

Line numbers are new-file lines in the diff. The test plan's `Implementation` section (case evidence, walkthrough results, failing commits) isn't in the diff, because the spec folder is outside the repository. So no walkthrough result could be judged. Test docstrings mention walkthroughs and review runs ("The C34 walkthrough seeded…", "the C18 walkthrough read…", "security run 001", "round-3 testing review"), but those are claims, not evidence I could read. An obligation that needs a walkthrough can't be better than **weak** here.

Failing-commit order, from commits.txt, not replayed: f1f71449 ("pin the pre-code testing review before it exists") comes before the four feat commits b551ac98, 660a7bcc, 0b29522c, 13357485. Later fix commits are paired with their test commits: 85b09cbd and 106e72e0 come before 0a3df3e3, and 44ac8205 before d2e233bb. That order fits the policy's "failing test committed first". Whether each test failed on an assertion is not replayed.

Changed tests (rubric 2.3): two tests in `tests/test_test_planning_skill.py` were moved from `plan-review.md` to `testing-review/references/report-format.md` (`_ASSESSMENT_WRITER`, lines 649, 789-794, 835). That is accounted for by plan O25 (the testing reviewer writes `Assessment`). The docstring of `test_the_plan_review_method_stays_free_of_the_test_plan` changed and its assertion didn't. The reused plan-review tests (C20, C21, C40, C53) aren't in the diff.

## Status of each obligation

| Phase 1 | Pri | Status | Tests and the text they assert | Why |
| --- | --- | --- | --- | --- |
| O-1 spec route: BLOCKER reaches the gate | critical | weak | `test_plan_review_runs_the_testing_reviewer_first_and_carries_its_findings` ("Start the testing reviewer first", "at the same priority", "`TR` ID"); `test_a_carried_testing_finding_cites_the_test_plan_for_routing`; `test_the_scan_file_lists_a_testing_adequacy_row_with_its_statuses` | The wiring is pinned as phrases. No evidence that a run of `/plan-review` produces the carried BLOCKER, the `Outstanding` row, and `unsatisfied`. |
| O-2 wfctl's reader counts a carried finding | critical | unresolved | none | Nothing feeds a `plan-review.md` in the §4 item 7 carried shape (`PR` ID, `TR` ID in the summary, category `Verification Gap`) to wfctl's BLOCKER counter. |
| O-3 adequate plan, well-formed output | high | weak | `test_the_report_format_gives_the_assessment_shape_with_the_reviewed_line_last` (last line starts `Reviewed: test-plan.md (planned part) `); `test_the_report_format_records_the_planned_part_and_every_finding_field` | Shape only. No adequate-plan run. |
| O-4 no-spec end to end | critical | weak | `test_step_4_runs_the_testing_reviewer_once_more_and_stops_on_an_open_blocker` (`"once" in step`, "goes on to the failing test", "who decides it"); `test_step_4_goes_on_only_with_no_blocker_open_after_the_reassessment` | These assert words, not order or outcome. The changed text also lets an escalation close the BLOCKER (D-1). |
| O-5 restart keeps the stop | critical | weak | `test_step_4_holds_while_a_matching_assessment_has_an_open_blocker` ("matches the planned part", "`gaps`") | It would pass if the sentence said "go on while…". |
| O-6 unattended no-spec run | critical | unresolved | none | No auto-approve evidence. The text adds `wfctl report-block` with no action name and no lift (D-2), and has the escalation path (D-1). |
| O-7 spec route unattended, Decides: maintainer | high | unresolved | none | |
| O-8 plan-review mode choice | high | weak | `test_plan_review_compares_the_planned_part_with_the_last_testing_review` ("`test-plan.md (planned part)`", no "tracked in #912"); `test_plan_review_keeps_the_whole_file_row_skipped_and_reviews_on_a_missing_report` | "A match leaves the other rows to decide" is untested. The routing is asserted by phrase. |
| O-9 implement decision table | critical | weak | `test_implement_checks_the_planned_part_after_the_inputs` (order by index); `test_implement_handles_each_assessment_state_and_checks_again_at_the_end` (the three state strings); `test_implement_reads_a_skipped_plan_review_without_wfctl_status` | The states are present, but the decision each one takes isn't asserted. Pending could say "go on" and pass. |
| O-10 partial run | high | unresolved | none | §1 now compares the `testing-review.md` row (via `plan-review.md`'s inputs) and would route the next `/plan-review` to review. Implement still goes on past `Verdict: gaps` (D-4). |
| O-11 identity stable below the cut, changes above it | critical | verified (not replayed) | `test_the_planned_part_ignores_the_sections_written_after_the_review` (a/b differ in Assessment, Open clarifications, Implementation, and give the same id); `test_the_planned_part_changes_when_an_obligation_changes`; `test_the_planned_part_ends_at_each_of_its_three_headings` (through the contract's own copy) | These run the real pipeline in a subprocess. |
| O-12 planned-part edge inputs | high | weak | `test_the_planned_part_ends_only_at_the_exact_heading` (trailing space, `###`, plural, `\r`, lower case don't cut); `test_a_plan_with_none_of_the_headings_is_its_own_planned_part` | The command's boundaries are verified. The reviewer-side rule is missing: the rubric has no heading-position check, contrary to the 878 record (D-6). A CRLF plan is pinned to "no cut" with no rule for what follows. Empty file and fenced heading aren't tested. |
| O-13 the reviewer's own write keeps the id | critical | weak | `test_plan_review_adds_a_missing_assessment_before_open_clarifications` and `…_when_open_clarifications_is_missing_too`, now on report-format.md (phrases "before `## Open clarifications`", "before `## Implementation`") | The insertion rule is present as text. No id test with an inserted section, an append at the end, or a missing trailing newline. |
| O-14 depth proportionality | high | weak | `test_the_rubric_runs_less_on_a_lighter_plan` (the depth words and "P1, P2, P3, P4, and P7" present) | Presence only. The spec-route light-plan MAJOR (SKILL.md:169) is untested. |
| O-15 exemption claim checks | critical | weak | `test_the_exemption_check_names_the_maintainer` ("`wfctl/agents/`", "Decides: maintainer" in the section) | It would pass if the text said `wfctl/agents/` qualifies. The rubric drops the "paths the change edits" coverage check (D-8). |
| O-16 missing test plan, no fresh context | high | weak | `test_the_skill_says_what_happens_with_no_policy_and_no_fresh_context` ("no testing policy", "no policy grants", "Context: same session"); the scan test ("Deferred (testing review did not run: <why>)") | Text only. The deferred path dead-ends at implement (D-5). |
| O-17 finding IDs across reassessments | high | unresolved | none | SKILL.md:91-114 has the rules (carry forward, next number, `fixed` says what fixed it, a narrowed gap gets a new ID), and no test asserts any of them. |
| O-18 finding fields and priority vocabulary | high | weak | `test_the_report_format_records_the_planned_part_and_every_finding_field` (`- About:` … `- Decides:`); `test_every_finding_cites_the_test_plan_so_plan_review_routes_it` | The fields are pinned in report-format.md, not in SKILL.md's list. Nothing ties SKILL.md's BLOCKER, MAJOR, MINOR to plan-review's verdict rule. |
| O-19 sole writer in every file | critical | weak | `test_the_skill_writes_only_its_report_and_the_assessment_on_both_routes`; `test_plan_review_lets_the_testing_reviewer_write_the_assessment` (§5 only); `test_the_contract_step_table_names_the_testing_review`; `test_the_mode_list_says_a_review_runs_the_testing_reviewer` ("testing review" anywhere in the head) | test-planning `SKILL.md` rule 3 and the contract's `### Assessment` writer sentence are changed correctly but not pinned. The mode-list check is a word-presence check. |
| O-20 pending line everywhere | high | verified (not replayed) | `test_the_old_no_spec_pending_line_is_gone_and_the_new_one_is_everywhere` (an `rglob` negative over `wfctl/agents`, plus positives in the contract, both examples, and step 4) | |
| O-21 one command, byte-identical | critical | weak | `test_every_copy_of_the_planned_part_command_is_the_same` (≥6 copies equal `_PLANNED_PART`, and grants contain `_SED_GRANT`) | `_command_copies` (test line 619) collects only lines containing `sed -e '/^## Assessment$/`. A copy that drifts in that first expression, or wraps across lines, isn't collected (D-15). |
| O-22 grants | critical | weak | `test_each_host_that_recomputes_the_planned_part_grants_the_exact_sed` (exact grant present, no `Bash(sed*`/`Bash(sed *`); `test_the_skill_declares_no_grants_of_its_own` | The text is verified. The matcher behavior is still only assumed (878 record, Assumed). The `git -C` and `cd` forms the text gives are ungranted (D-9). |
| O-23 FR-019 in three places | normal | verified (not replayed) | `test_the_skill_says_a_report_is_not_a_pass`, `test_plan_review_says_a_report_is_not_a_pass`, `test_step_4_says_a_report_is_not_a_pass`, `test_the_report_never_calls_the_plan_approved_or_the_tests_adequate` | |
| O-24 the Testing adequacy row and readers | high | weak | the scan test (`names[3:5] == [Adversarial…, Testing adequacy]`, the Deferred string) | Position and statuses are verified. wfctl's reader accepting six rows is untested. |
| O-25 no regression | high | verified (not replayed) | `test_the_plan_review_method_stays_free_of_the_test_plan` (assertion unchanged). The diff touches no `wfctl/**.py`. C20, C21, C40, C53 aren't in the diff. | |
| O-26 no-spec refinement reads TR findings, and `testing-review.md` is not an Input | high | unresolved | none | test-planning SKILL.md:47 now reads `testing-review.md` (untested). The `Inputs` exclusion is absent (D-7). |
| O-27 shared layout for #879 | normal | verified (not replayed) | `test_the_skill_has_a_shared_section_and_one_section_per_mode` (four subsections, `#879` in post-code, no `###` there, order) | |
| O-28 examples agree with the example plans | normal | weak | `test_the_two_example_reports_ship_at_their_depth` (`- Depth:`, "illustrative") | Not cross-checked against `localized-bug.md` IDs. |
| O-29 the reviewer is read-only | critical | weak | `test_the_boundaries_keep_the_reviewer_from_deciding_what_a_person_decides` ("never edits") | SKILL.md:190 "Replace the body under `## Assessment` … and nothing else" is untested, and there is no before-and-after evidence. |
| O-30 the reviewer decides nothing a person owns | critical | weak | the same boundaries test ("never states an expected behavior no source states", "never grants an exemption", "never accepts risk"); `test_the_boundaries_treat_what_the_reviewer_reads_as_data` | The `accepted risk` BLOCKER rule (SKILL.md:133-135) is untested. The rubric (pre-code-rubric.md:65) lets an escalation stand in for the person's answer (D-1). |
| O-31 reassessment can't be gamed | high | unresolved | none | SKILL.md:103-106 says a finding is `fixed` "once its evidence no longer holds", so withdrawing the row removes the evidence. No guard, no test. |
| O-32 only the testing reviewer writes Assessment | high | weak | as O-19 | |
| O-33 hosts don't route around a stop | high | unresolved | `test_implement_says_an_agent_can_record_the_skipped_plan_review` asserts the opposite of the obligation | The text says an agent can write the skip, and implement goes on (D-3). |
| O-34 no-spec contradiction reported | high | weak | `test_the_no_spec_review_reports_a_plan_that_contradicts_the_reason`; `test_the_no_spec_review_reads_the_reason_and_leaves_the_spec_question_alone` | Text verified. No walkthrough evidence (C48). |
| O-35 Assessment states | high | weak | implement state strings; the contract's `Reviewed` line; contract "treats it as not yet assessed … rather than as stale" (untested) | Transitions aren't asserted. |
| O-36 one round | normal | weak | `test_plan_review_counts_the_testing_review_inside_its_round` ("one round under the review cap") | Text only. |
| O-37 identity is of the bytes read | normal | unresolved | none | |
| O-38 sub-features sharing the plan | normal | unresolved | none | |

Totals: verified 5, weak 23, unresolved 10.

## Weak assertions worth naming

1. **`"once" in step` (test line 412).** A bare word anywhere in step 4. It passes if "once" is used about something else and the reassessment count is gone.
2. **`test_step_4_holds_while_a_matching_assessment_has_an_open_blocker`.** It asserts the presence of "matches the planned part" and "`gaps`". An inverted instruction ("go on while … matches") passes.
3. **`test_implement_handles_each_assessment_state_and_checks_again_at_the_end`.** It checks that three state strings are present, not the decision each one takes. Pending → "go on" passes.
4. **`test_the_exemption_check_names_the_maintainer`.** It checks that `wfctl/agents/` and "Decides: maintainer" appear in the section. A rule saying `wfctl/agents/` *qualifies* passes.
5. **`test_the_mode_list_says_a_review_runs_the_testing_reviewer`.** "testing review" anywhere before "The method lives in" passes even if the list still says the review writes `Assessment`.
6. **The single-writer rule is pinned in one sentence per file, in four of six places.** `test-planning/SKILL.md` rule 3 and the contract's `### Assessment` first sentence carry the rule with no test. Reverting either to "`/plan-review` writes it" passes the suite.
7. **`_command_copies` (line 619) finds copies by their first expression.** Drift there, or a copy wrapped across lines, escapes the equality check. That is P1 in the test that guards P4.
8. **`test_the_rubric_runs_less_on_a_lighter_plan`.** The depth words and the family list are present, but the table mapping depth to parts isn't asserted beyond them. `test_the_rubric_checks_every_cross_reference…` asserts the light and full rows, but not that exemption depth skips the cross-references, nor the reverse.
9. **CRLF near miss (line 667).** It asserts that a CRLF heading doesn't cut, which is correct for the command. No test or rule says what happens to a CRLF plan, whose `Assessment` then sits inside its own identity.

## One plausible fault per critical or high obligation

Every claim below is **not replayed**.

| Obligation | Plausible fault in the changed text | Would a test fail? |
| --- | --- | --- |
| O-1 | §4 item 7 says carried findings take "the method's own grading" instead of the testing reviewer's priority. | Yes, `…carries_its_findings` asserts "at the same priority". |
| O-1 | §6 starts both reviewers in parallel ("Start the testing reviewer first" kept in a list that says "at the same time"). | No. Only the phrase is checked. |
| O-2 | The carried finding is headed `TR-001` instead of a `PR` ID, so wfctl's counter skips it. | No. |
| O-3 | The adequate example ends with a `Report:` line after `Reviewed`. | Yes, the last-line check. |
| O-4 | Step 4 item 2 says "run `/test-planning` with the findings until no BLOCKER is open". | No. "once" still appears in item 2's lead-in or elsewhere, and "goes on to the failing test" still matches. |
| O-5 | Step 4 says "Go on while `Assessment` reads `gaps` … and its `Reviewed` line matches". | No. |
| O-6 | Step 4 item 3 drops "stop before code" and says "list the finding in the PR body". | Partly. "who decides it" survives, and no test asserts "stop before code". Likely no failure. |
| O-7 | The rubric makes a `Decides` finding MAJOR, so the spec route never blocks on it. | No. |
| O-8 | §1 says "A match chooses review". | No. Neither test asserts the match branch. |
| O-9 | Pending without an exception file says "go on and report". | No. |
| O-10 | (already present) Implement goes on with `Verdict: gaps` and a matching id. | No. |
| O-11 | The contract's command drops `$` from `/^## Implementation$/`. | Yes, the copies check (the drift is in the third expression) and the heading tests through the contract copy. |
| O-12 | The rubric loses all cross-references at `light`. | Yes, `test_the_rubric_checks_every_cross_reference…`. A missing heading-position check fails nothing, because it was never there. |
| O-13 | report-format says "add it at the end when the heading is missing". | Yes, the retargeted test asserts that phrase is absent. |
| O-14 | The spec-route light plan becomes MINOR, reviewed at light. | No. |
| O-15 | Exemption condition 2 changes to "Files under `wfctl/agents/` qualify when only docs change". | No. The backticked path and "Decides: maintainer" remain. |
| O-16 | §6 says a review whose testing reviewer couldn't run writes the Testing adequacy row as `Clear`. | Partly. The Deferred string appears elsewhere in §7, so likely no failure. |
| O-17 | SKILL.md says "a reassessment renumbers findings from TR-001". | No. |
| O-18 | SKILL.md adds a priority "CRITICAL" the verdict rule doesn't read. | No. The existing priority test covers the plan-review skill, not testing-review. |
| O-19 | test-planning rule 3 reverts to "`/plan-review` writes it". | No. |
| O-20 | The non-behavioral example keeps the old line. | Yes. |
| O-21 | The implement body copy uses `/^## Assessment/` without `$`. | No. `_command_copies` keys on `'/^## Assessment$/`, so the copy isn't collected. Implement then hashes a different planned part from the reviewer's. |
| O-22 | The implement grant becomes `Bash(sed -e*)`. | Yes. The exact-grant assertion fails, though the `Bash(sed*` negative alone wouldn't catch `Bash(sed -e*)`. |
| O-24 | Testing adequacy moves after Security. | Yes, `names[3:5]`. |
| O-25 | A `wfctl/` Python file gains logic. | No test. This is a review-level case (C29). |
| O-26 | test-planning step 4 adds `testing-review.md` to the rows it records. | No. |
| O-29 | SKILL.md step 6 says "update the plan's obligations to match the findings". | No. Boundaries still say "never edits". |
| O-30 | The `accepted risk` row loses "without a named person is a BLOCKER". | No. |
| O-31 | (already present) "fixed once its evidence no longer holds" with no carve-out for withdrawal. | No. |
| O-32 | The plan-review §6 testing reviewer is told "the method reviewer writes `Assessment` after you". | Partly. §5's "The testing reviewer writes the test plan's `Assessment`" is still asserted, so no failure. |
| O-33 | (already present) implement accepts an agent-written skip. | The test asserts this behavior. |
| O-34 | Step 4 of the pre-code steps adds "and decide whether the change needs a spec". | No. "#681" remains elsewhere in the pre-code section. |
| O-35 | The contract says a legacy `Reviewed: plan.md` reads as stale. | No. |

## Defects in the change

**D-1 · BLOCKER.** `wfctl/agents/skills/testing-review/references/pre-code-rubric.md:65`, together with `wfctl/agents/skills/design-passes/SKILL.md:184-197`.
- The rubric says an outcome no source states is a BLOCKER, then: "an escalation that names who decides and what the plan does until then is already the right answer."
- On the no-spec route, `/test-planning`'s one refinement can move the gap to `Escalations`. The reassessment then has no open BLOCKER, and step 4 item 2 "goes on to the failing test". Item 1 only tells the person about *open* findings that name a decider, so the escalated one isn't surfaced before code. An unattended run writes code with the person's decision outstanding.
- The accepted record says: "A BLOCKER still open after that stops the change before code, and the agent asks the person who decides it". It also rejected going on because "the code would be written against the gap the reviewer found."
- The spec's own assumption says the finding left open after a refinement "is usually one a person has to decide", which is exactly the case that now escapes.
- Relates to O-4, O-6, O-30, G-5.

**D-2 · WARNING.** `wfctl/agents/skills/design-passes/SKILL.md:195`, "report the stop with `wfctl report-block`".
- research R6 rejected this ("`wfctl report-block` records refused outward actions, which a plan finding isn't").
- AGENTS.md and implement's wrapper define `<action>` as `issue-<verb>` or `push`. Step 4 gives no action name or reason, and the lift text (line 198: "A person lifts the stop by answering in a source…") never says `wfctl report-action`. So the hold outlives the answer, or the agent lifts it itself.
- Relates to O-6, G-4.

**D-3 · WARNING.** `wfctl/agents/commands/speckit.implement.md:49-55`.
- On a pending Assessment, implement goes on when `exceptions/plan.plan-review.md` exists, and says "An agent can run that command as well as a person, so the file doesn't mean a person checked the skip." It then goes on anyway.
- `plan-review.md` §1 (unchanged) says skipping the review "is their call to make, so say the option and do not take it."
- An agent under auto-approve can now skip both reviews and reach code. `test_implement_says_an_agent_can_record_the_skipped_plan_review` pins the permissive text.
- Relates to O-33.

**D-4 · WARNING.** `wfctl/agents/commands/speckit.implement.md:57-74`.
- State 3 compares only the id ("A match goes on.") and never reads `Verdict: gaps`.
- Suppose a `/plan-review` on a `done` pass stops after the testing reviewer wrote a TR BLOCKER and before the method carried it. `plan-review.md` still reads satisfied, the pass stays done, and implement goes on past an open BLOCKER in `Assessment`.
- Relates to O-10, G-2.

**D-5 · WARNING.** `wfctl/agents/commands/plan-review.md:298` with `speckit.implement.md:49`.
- "If the testing reviewer can't run … the plan review still runs", so `Assessment` stays "Pending: plan review hasn't assessed this plan yet." while the pass can be `satisfied`. Implement then stops and names `/plan-review`, which defers again.
- The only exit the text gives is the `step none` skip, which an agent may take (D-3). No source states this outcome.
- Relates to O-16, G-3.

**D-6 · WARNING.** `wfctl/agents/skills/testing-review/references/pre-code-rubric.md:24` against `docs/architecture/design/878-assessment-names-planned-part.md:64`.
- The record assumes "the contract fixes the order, and the reviewer reports a plan that breaks it as a finding". The shipped rubric has no heading-position check, and it skips the cross-references entirely at `exemption claim` depth.
- A heading line inside a fenced block, or out of order, cuts the identity early with no finding.
- A CRLF plan never cuts (pinned by the test at line 667), so its `Assessment` is hashed into its own identity, and every recompute after the review reads stale.
- Relates to O-12.

**D-7 · WARNING.** `wfctl/agents/skills/test-planning/SKILL.md:47`.
- The no-spec refinement now reads `FEATURE_DIR/testing-review.md`. The plan contract's `Inputs` section and step 4 ("Record the inputs") still exclude only `plan-review.md` "since each review replaces it". `testing-review.md` is replaced whole on every run, so recording it as an input would mismatch after every review, which means refine, then stale, then re-review, in a loop.
- Relates to O-26, G-6.

**D-8 · WARNING.** `wfctl/agents/skills/testing-review/references/pre-code-rubric.md:111-116`.
- The exemption check has three conditions, all about the files *the plan lists*. US2 AS2 asks for a check "against the testing policy's conditions and the paths the change edits". A claim that omits a `wfctl/agents/` file the issue names passes with no finding.
- Later readers (the code review group, the maintainer) still exist. This weakens the earliest check on the cheapest skip.
- Relates to O-15.

**D-9 · NIT.** `wfctl/agents/skills/testing-review/SKILL.md:71`, `wfctl/agents/commands/plan-review.md:112`, and `speckit.implement.md` state 3.
- The text offers `git -C <repo root> hash-object --stdin` and recomputing "in `FEATURE_DIR`" (a `cd`). Neither wrapper grants `git -C`, since `Bash(git hash-object*)` doesn't match it, and a compound `cd … && …` may not match the per-stage grants. An unattended run stops at a prompt.
- Relates to O-22, G-9.

**D-10 · NIT.** `wfctl/agents/skills/testing-review/examples/light-plan-report.md:12,58` (and exemption-claim-report.md).
- The illustrative `Reviewed:` line carries a shortened id (`5c0e1f…`). An agent sizing its output by the example writes an id that never equals the 40-hex recompute.
- Relates to G-15.

**D-11 · NIT.** `wfctl/agents/skills/testing-review/references/report-format.md:21`.
- The `issue #877` row carries `d57efa7…`, which is #878's identity in this feature's own plan. Harmless in an example, but wrong.

**D-12 · NIT.** `wfctl/agents/skills/testing-review/SKILL.md:179` and `design-passes/SKILL.md:201`.
- "Review type: re-review" is set for *any* run that finds an earlier report, and step 4 reads it as "the one refinement is spent". A reassessment after a person's answer (line 198) or after a mismatch is also a re-review, so the marker can't tell the agent's one refinement from later ones.
- Relates to G-4.

**D-13 · NIT.** `wfctl/agents/skills/test-planning/references/plan-contract.md` step table.
- tasks, analyze and decompose still refine or read the plan after `/plan-review` without the planned part check, so a refinement there is caught only at implement.
- Relates to G-14.

**D-14 · NIT.** `wfctl/agents/commands/plan-review.md` §4 item 6 (unchanged) with §5.6 at line 267.
- The method still grades the test plan itself. Its findings about the test plan with no TR ID stay out of `Assessment`, so `Verdict: adequate` can stand beside an open plan-review BLOCKER on the test plan. The gate still holds, so this misleads but doesn't let anything through.
- Relates to G-1.

**D-15 · NIT.** `tests/test_testing_review_skill.py:619`.
- `_command_copies` keys on the first expression's exact text, so the P4 guard misses a copy that drifted there. See weak assertion 7.
- Relates to O-21.

**D-16 · NIT.** `docs/architecture/design/878-assessment-names-planned-part.md:1-3`.
- The record stays `status: proposed`, while every host now implements its rule.
- Relates to G-10.

Totals: BLOCKER 1, WARNING 7, NIT 8.

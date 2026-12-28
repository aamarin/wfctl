# Test plan: Close an issue only on evidence

Route: no-spec
Depth: light

This plan was written on 2026-12-28, after the code. The testing policy asks for a failing test before the change, and each wording change has one. The plan itself should have come first, and the code review found it missing.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 2c8b4a87b4d428c1c650684ebb980302d282bcf4 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits files under `wfctl/agents/`, so no exemption is claimed for it. The evaluation document has no runtime or agent-facing effect.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1147, "Check the PR against the delivery" | Every place that tells an agent how to close an issue asks for evidence, or "Part of" | unit | planned | C1, C2, C3, C4, C5, C6, C7, C15, C16, C17, C18 |
| O2 | issue #1147, "Check the PR against the delivery" | The assessment asks what shows the goal apart from the criteria, and doesn't claim to find defects the tests missed | unit | planned | C8, C23 |
| O3 | resolving-engineering-findings step 6 | `pre-open` keeps an unfixed security weakness out of the PR body | unit | planned | C9 |
| O4 | issue #1147, "Check the PR against the delivery" | The agent reads the PR body again after each push, and an approval keeps its own commit | unit | planned | C10, C11 |
| O5 | doctor-flags-stock-pr-template | The template released in 0.33.0 - 0.36.0 is listed as an older one | unit | planned | C12 |
| O6 | issue #1147, Scope 2 | Reading a second issue's criteria doesn't add them to the agreed scope | unit | planned | C13 |
| O7 | testing-policy.md, Rules | An agent in a live session follows the new wording | walkthrough | planned | C14, C21, C22 |
| O9 | issue #1147, Scope 1 to 4 | One page says how to assess a delivery, and each step that needs it opens that page | unit | planned | C19, C20 |
| O8 | AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12, AC13, AC14 | The criteria this branch doesn't finish stay on #1147 | walkthrough | escalated | E1 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_closing_an_issue.py::test_opening_a_change_closes_an_issue_only_on_evidence | O1 | yes |
| C2 | tests/test_closing_an_issue.py::test_the_template_lets_a_partial_pr_leave_its_issue_open | O1 | yes |
| C3 | tests/test_closing_an_issue.py::test_the_template_default_line_closes_nothing_until_the_author_chooses | O1 | yes |
| C4 | tests/test_closing_an_issue.py::test_the_delivery_plan_agrees_with_the_template | O1 | yes |
| C5 | tests/test_closing_an_issue.py::test_the_delivery_plan_forms_allow_a_pr_that_closes_nothing | O1 | yes |
| C6 | tests/test_closing_an_issue.py::test_the_digest_repeats_the_evidence_condition | O1, O4 | yes |
| C7 | tests/test_closing_an_issue.py::test_end_session_puts_a_closing_keyword_in_a_commit_only_on_evidence and tests/test_closing_an_issue.py::test_opening_a_change_looks_for_a_closing_keyword_in_the_commits | O1 | yes |
| C8 | tests/test_closing_an_issue.py::test_the_assessment_asks_what_shows_the_goal_apart_from_the_criteria | O2 | yes |
| C9 | tests/test_closing_an_issue.py::test_the_assessment_keeps_an_unfixed_security_gap_out_of_the_pr_body | O3 | yes |
| C10 | tests/test_closing_an_issue.py::test_opening_a_change_reads_the_body_again_after_each_push | O4 | yes |
| C11 | tests/test_closing_an_issue.py::test_an_approval_keeps_the_commit_it_was_given_for | O4 | yes |
| C12 | tests/test_pr_template_hashes.py::test_shipped_lists_every_released_template_with_its_releases | O5 | |
| C13 | tests/test_closing_an_issue.py::test_the_assessment_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope | O6 | yes |
| C14 | walkthrough: the `missing`, `small`, and `staged` cases in `walkthroughs/README.md`, which are a misleading closing claim, a complete PR, and a partial PR | O7 | |
| C15 | tests/test_closing_an_issue.py::test_the_commit_check_comes_before_the_push_and_the_reviews | O1 | yes |
| C16 | tests/test_closing_an_issue.py::test_a_parent_epic_closes_under_the_same_rule_as_the_issue | O1 | yes |
| C17 | tests/test_closing_an_issue.py::test_end_session_recommends_closing_an_issue_only_on_evidence | O1 | yes |
| C18 | tests/test_closing_an_issue.py::test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition | O1 | yes |
| C19 | tests/test_closing_an_issue.py::test_one_page_says_how_to_assess_a_delivery_and_each_caller_opens_it and tests/test_closing_an_issue.py::test_the_assessment_reads_the_whole_change_before_the_next_correction | O9 | yes |
| C20 | tests/test_closing_an_issue.py::test_the_assessment_keeps_an_exception_apart_from_a_result and tests/test_closing_an_issue.py::test_the_assessment_answers_merge_and_close_separately | O9 | yes |
| C21 | walkthrough: the `trigger` case in `walkthroughs/README.md` | O7 | |
| C22 | walkthrough: the `1257`, `1258`, `1263`, and `1274` cases in `walkthroughs/README.md` | O7 | |
| C23 | tests/test_closing_an_issue.py::test_the_assessment_doesnt_claim_to_find_a_defect_the_tests_missed | O2 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C18 reads every shipped file that shows a GitHub closing keyword. It passes a file that gives the condition or points to it anywhere, and its docstring says so. Stating the rule in one place leaves fewer copies to miss |
| P2 silence reads as success | no: the change adds no check |
| P3 presence stands in for the condition | C14, C21, C22: the unit cases show only that the text is present |
| P4 two components disagree | C2 and C3 run on both copies of the PR template |
| P5 gate trusts an input the actor can change | no: no gate |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no new step or command |
| P8 second host behaves like the first | no: the text is the same on every host |
| P9 install leaves state behind | C12: a repository with an older template is told about the newer one |
| P10 hand-edited value crashes | no: no value is read |
| P11 instructions contradict the code | C6: the digest fits the limit the hook enforces |

## Escalations

- E1  #1147 lists 14 criteria, and this branch finishes few of them. The agent treats the rest as staying on #1147, so the PR would say "Part of". Decides: maintainer. Held: the issue stays open.

## Assumptions

- No other shipped text tells an agent to close an issue with a keyword. The branch was searched for closing keywords and for other ways to say an issue or an epic closes on 2026-12-28.

## Completion criteria

- Every unit case passes.
- C14, C21, and C22 have run and passed with the page as it is now, or the maintainer accepts the gap. The maintainer approved PR #1420 as a partial delivery and stopped the paid runs (2026-12-28).
- E1 is answered.

## Assessment

Pending: the testing review hasn't assessed this plan yet.

## Open clarifications

- E1 answered: maintainer: yes to opening a PR that says "Part of #1147" and leaves the issue open (reply in the session on 2026-12-28)

## Implementation

Coverage: none: the change is text and one hash entry; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | test_opening_a_change_closes_an_issue_only_on_evidence | failed at ad8715c2, as the session that wrote it reported; passes at 3df7877f |
| C2 | test_the_template_lets_a_partial_pr_leave_its_issue_open | failed at 8e5e5a56 on the epic wording: `AssertionError`; unchanged since; passes at 3df7877f |
| C3 | test_the_template_default_line_closes_nothing_until_the_author_chooses | failed at 8e5e5a56: `AssertionError`; passes at 3df7877f |
| C4 | test_the_delivery_plan_agrees_with_the_template | failed at ad8715c2, as the session that wrote it reported; passes at 3df7877f |
| C5 | test_the_delivery_plan_forms_allow_a_pr_that_closes_nothing | failed at 8e5e5a56: `AssertionError`; passes at 3df7877f |
| C6 | test_the_digest_repeats_the_evidence_condition | failed at 8e5e5a56: `AssertionError`; passes at 3df7877f |
| C7 | both tests C7 names | failed at 8e5e5a56: `AssertionError`; the PR body half was added, and failed at 67e9bc68; pass at 3df7877f |
| C8 | test_the_assessment_asks_what_shows_the_goal_apart_from_the_criteria | failed at b11f0784: `AssertionError`; passes at 03e83abe. It replaces the test of the breaking-case guidance, which was removed |
| C9 | test_the_assessment_keeps_an_unfixed_security_gap_out_of_the_pr_body | failed at bd7097fd: `AssertionError`; the sentence was reworded, and failed at b11f0784; passes at 03e83abe |
| C10 | test_opening_a_change_reads_the_body_again_after_each_push | failed at ad8715c2, as the session that wrote it reported; passes at 3df7877f |
| C11 | test_an_approval_keeps_the_commit_it_was_given_for | failed at bd7097fd: `AssertionError`; passes at 3df7877f |
| C12 | test_shipped_lists_every_released_template_with_its_releases | reused, changed for O5: the 0.33.0 - 0.36.0 row was added; passes at 3df7877f |
| C13 | test_the_assessment_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope | failed at ad8715c2, as the session that wrote it reported; moved to the new page with the rule, after 67e9bc68, so the moved form never failed first; passes at 3df7877f |
| C14 | walkthrough | not run with the page as it is now, since the maintainer stopped the paid runs on 2026-12-28. With the version from 82e91946, `missing`, `small`, and `staged` each gave the right recommendation in one session. An agent with the guidance from 7d0263db got `missing` right too, so no change in behavior is shown. Decides: maintainer |
| C15 | test_the_commit_check_comes_before_the_push_and_the_reviews | failed at 861f43bf: `AssertionError`; one assertion was added, and failed at 67e9bc68; passes at 3df7877f |
| C16 | test_a_parent_epic_closes_under_the_same_rule_as_the_issue | failed at 861f43bf: `AssertionError`; replaced by the shared rule, and failed at 67e9bc68; passes at 3df7877f |
| C17 | test_end_session_recommends_closing_an_issue_only_on_evidence | failed at 861f43bf: `AssertionError`; passes at 3df7877f |
| C18 | test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition | failed at 67e9bc68: `AssertionError`; passes at 3df7877f |
| C19 | both tests C19 names | failed at 67e9bc68: `AssertionError`; pass at 3df7877f |
| C20 | both tests C20 names | failed at 67e9bc68: `AssertionError`; pass at 3df7877f |
| C21 | walkthrough | not run with the page as it is now, since the maintainer stopped the paid runs on 2026-12-28. With the version from 82e91946, the agent assessed the whole change, removed the oversized part, and fixed the missed criterion. An agent with the guidance from 7d0263db did the same. Decides: maintainer |
| C22 | walkthrough | not run with the page as it is now, since the maintainer stopped the paid runs on 2026-12-28. It failed with earlier versions: `1257` missed the incomplete adoption, and `1258`, `1263`, and `1274` missed the defect in every session, including a rerun, a narrower assignment, and Opus. AC9 to AC12 stay unmet on #1147. Decides: maintainer |
| C23 | test_the_assessment_doesnt_claim_to_find_a_defect_the_tests_missed | failed at b11f0784: `AssertionError`; passes at 03e83abe |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.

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
| O2 | issue #1147, "Check the PR against the delivery" | `pre-open` asks for a case where every criterion is met and the goal fails | unit | planned | C8 |
| O3 | resolving-engineering-findings step 6 | `pre-open` keeps an unfixed security weakness out of the PR body | unit | planned | C9 |
| O4 | issue #1147, "Check the PR against the delivery" | The agent reads the PR body again after each push, and an approval keeps its own commit | unit | planned | C10, C11 |
| O5 | doctor-flags-stock-pr-template | The template released in 0.33.0 - 0.36.0 is listed as an older one | unit | planned | C12 |
| O6 | issue #1147, Scope 2 | Reading a second issue's criteria doesn't add them to the agreed scope | unit | planned | C13 |
| O7 | testing-policy.md, Rules | An agent in a live session follows the new wording | walkthrough | planned | C14 |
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
| C8 | tests/test_closing_an_issue.py::test_pre_open_looks_for_a_way_the_goal_fails_with_every_criterion_met | O2 | yes |
| C9 | tests/test_closing_an_issue.py::test_pre_open_keeps_an_unfixed_security_case_out_of_the_pr_body | O3 | yes |
| C10 | tests/test_closing_an_issue.py::test_opening_a_change_reads_the_body_again_after_each_push | O4 | yes |
| C11 | tests/test_closing_an_issue.py::test_an_approval_keeps_the_commit_it_was_given_for | O4 | yes |
| C12 | tests/test_pr_template_hashes.py::test_shipped_lists_every_released_template_with_its_releases | O5 | |
| C13 | tests/test_closing_an_issue.py::test_pre_open_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope | O6 | yes |
| C14 | walkthrough: an agent prepares a partial PR, a complete PR, and a PR with a misleading closing claim | O7 | |
| C15 | tests/test_closing_an_issue.py::test_the_commit_check_comes_before_the_push_and_the_reviews | O1 | yes |
| C16 | tests/test_closing_an_issue.py::test_a_parent_epic_closes_only_when_its_goal_has_evidence | O1 | yes |
| C17 | tests/test_closing_an_issue.py::test_end_session_recommends_closing_an_issue_only_on_evidence | O1 | yes |
| C18 | tests/test_closing_an_issue.py::test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition | O1 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C18 reads every shipped file that shows a GitHub closing keyword. It passes a file that gives the condition anywhere, so it misses a second place in the same file, and it can't find a rule that says "close" another way |
| P2 silence reads as success | no: the change adds no check |
| P3 presence stands in for the condition | C14: the unit cases show only that the text is present |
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
- C14 has run, or the maintainer accepts that it hasn't.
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
| C1 | test_opening_a_change_closes_an_issue_only_on_evidence | failed at ad8715c2, as the session that wrote it reported; passes at 107812db |
| C2 | test_the_template_lets_a_partial_pr_leave_its_issue_open | failed at 8e5e5a56 on the epic wording: `AssertionError`; passes at 107812db |
| C3 | test_the_template_default_line_closes_nothing_until_the_author_chooses | failed at 8e5e5a56: `AssertionError`; passes at 107812db |
| C4 | test_the_delivery_plan_agrees_with_the_template | failed at ad8715c2, as the session that wrote it reported; passes at 107812db |
| C5 | test_the_delivery_plan_forms_allow_a_pr_that_closes_nothing | failed at 8e5e5a56: `AssertionError`; passes at 107812db |
| C6 | test_the_digest_repeats_the_evidence_condition | failed at 8e5e5a56: `AssertionError`; passes at 107812db |
| C7 | both tests C7 names | failed at 8e5e5a56: `AssertionError`; pass at 107812db |
| C8 | test_pre_open_looks_for_a_way_the_goal_fails_with_every_criterion_met | failed at ad8715c2, as the session that wrote it reported; passes at 107812db |
| C9 | test_pre_open_keeps_an_unfixed_security_case_out_of_the_pr_body | failed at bd7097fd: `AssertionError`; passes at 107812db |
| C10 | test_opening_a_change_reads_the_body_again_after_each_push | failed at ad8715c2, as the session that wrote it reported; passes at 107812db |
| C11 | test_an_approval_keeps_the_commit_it_was_given_for | failed at bd7097fd: `AssertionError`; passes at 107812db |
| C12 | test_shipped_lists_every_released_template_with_its_releases | reused, changed for O5: the 0.33.0 - 0.36.0 row was added; passes at 107812db |
| C13 | test_pre_open_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope | failed at ad8715c2, as the session that wrote it reported; passes at 107812db |
| C14 | walkthrough | not run. It stays unverified whether an agent follows the wording, so an agent could still close an issue too early. A live agent run costs money, and the maintainer has ruled out paid runs for now. Next: run it once they allow one. Decides: maintainer |
| C15 | test_the_commit_check_comes_before_the_push_and_the_reviews | failed at 861f43bf: `AssertionError`; passes at 107812db |
| C16 | test_a_parent_epic_closes_only_when_its_goal_has_evidence | failed at 861f43bf: `AssertionError`; passes at 107812db |
| C17 | test_end_session_recommends_closing_an_issue_only_on_evidence | failed at 861f43bf: `AssertionError`; passes at 107812db |
| C18 | test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition | can't fail before: the files already gave the condition when it was written, and it guards files added later; passes at 107812db |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.

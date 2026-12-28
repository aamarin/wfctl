# Test plan: Pin the rule for closing issues in tests

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | e2282fe02dbc28887b47e32ee8a4c84ee56bdea2 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits a skill under
`wfctl/agents/`, so it doesn't qualify for the policy's exemption. The test for
the new clause is committed failing before the edit. The author also runs
`uv run wfctl install-skills` and reads the installed section, as the policy
asks.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | Both PR templates, the delivery plan template, `issue-grouping-patterns.md`, and the commit check in `opening-a-change` each allow a gap the maintainer accepted, by stating it or by pointing to `opening-a-change` Step 4, which states it | unit | planned | C1, C3 |
| O2 | AC2 | When a pushed commit has a closing keyword for an issue that should stay open, `opening-a-change` tells the agent to say in the PR body that the merge will close the issue, and who reopens it | unit | planned | C2, C5 |
| O3 | AC3 | The docstring of the test for shipped files says it can't find a place with no condition when another place in the same file gives it | walkthrough | planned | C4 |
| O4 | agreed-scope.md, Goal ("a test fails when one of them leaves the condition out") | Removing the accepted gap, or the pointer to it, from any one of the five places or from Step 4 fails a test | walkthrough | planned | C3 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new, in tests/test_closing_an_issue.py: one test reads all five places. Each template states the evidence condition with the accepted gap and applies the same rule to the epic. Each delivery plan form and the commit check point to Step 4. Step 4's own section states the accepted gap | O1 | |
| C2 | new, in tests/test_closing_an_issue.py: the part of Step 6 on the linked issue tells the agent to say in the PR body that the merge will close the issue, and who reopens it | O2 | yes |
| C3 | walkthrough: in a copy of the repository outside the worktree, remove the condition or the pointer from one place at a time, for each of the five places and for Step 4, and run C1. Each run fails and names that place. The unchanged copy passes | O1, O4 | |
| C4 | walkthrough: read the docstring of `test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition`, then run that test in the copy with a file that gives the condition in one place and leaves it out in another. The test passes, as the docstring says it would | O3 | |
| C5 | walkthrough: run `uv run wfctl install-skills --agent claude`, and read the clause in the installed `opening-a-change` | O2 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: it joins wrapped lines before it compares, so a rewrapped paragraph still passes. A reworded rule fails, and the author then checks the new wording |
| P2 silence reads as success | C3: a removed phrase has to fail the test |
| P3 presence stands in for the condition | C1: "The same rule decides whether it closes the epic" was present while nothing checked the rule it refers to, so C1 checks both |
| P4 two components disagree | C1: the two templates are separate files, so each one is read |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step, command, or option changes |
| P8 second host behaves like the first | no: the text is the same on every host |
| P9 install leaves state behind | no: `install-skills` overwrites the one file |
| P10 hand-edited value crashes | no: nothing is parsed |
| P11 instructions contradict the code | C1: a pointer to Step 4 is wrong if Step 4 no longer states the accepted gap, so C1 reads Step 4 too |

## Escalations

None.

## Assumptions

- The tests show that the files carry the rule. They don't show that a live
  agent follows it, which #1147 covers.

## Completion criteria

- C2 fails on the skill before the edit and passes after it.
- C1 passes, and C3 shows it failing for each place.
- C4 and C5 have run at the final commit.
- `wfctl verify` passes.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) No case checks the sentence that applies the closing rule to the epic in `issue-grouping-patterns.md`.
- TR-002 (MAJOR) O4 narrows the goal from every shipped file to five places and Step 4 without saying so, and two other files can lose all or part of the condition with no test failing.
- TR-003 (MINOR) C3 doesn't say to remove only the accepted gap clause, which is the loss the issue found.
- TR-004 (MINOR) P1 leaves out a match that is too broad, since the commit check's section names another skill's Step 4.

Reviewed: test-plan.md (planned part) 6cf22928575c353e11bbbba93e97c8f60b4c7d4a on 2026-12-28T11:44Z

## Open clarifications

None.

## Implementation

Coverage: no Python under `wfctl/` changed, so there are no changed lines to measure

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_closing_an_issue.py::test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted, for repository-template, shipped-template, delivery-plan-template, issue-grouping-patterns, commit-check, and step-4 | can't fail before: #1147 already fixed the wording, so C3 shows it can fail; passes at f4e315b9 |
| C2 | tests/test_closing_an_issue.py::test_the_pr_body_says_who_reopens_an_issue_a_pushed_commit_will_close | failed at 7e623b51: `AssertionError: assert 'say so in the PR body too, along with who reopens it' in '...'`; passes at f4e315b9 |
| C3 | walkthrough, with `wfctl fault run` on a copy of HEAD | ran at f4e315b9: 36 faults, 36 killed, each by the case for the place it broke. For each template: the whole condition removed, only the accepted gap removed, and the epic sentence removed. For the delivery plan template: the pointer removed. For issue-grouping-patterns.md: the pointer removed, and the parent sentence removed. For the commit check: the pointer removed. For Step 4: the condition removed, and only the accepted gap removed. The other faults broke the places in C6 - C10 and the clause in C2. "Part of" stayed in every file that has it |
| C4 | walkthrough, with `wfctl fault run` on a copy of HEAD | ran at f4e315b9: the docstring says the test "can't tell two places in one section apart". With the condition removed from one of the two places in end-session, which share a section, the test still passed, as the docstring says. Since 2d5109c8 the test reads each section, so it catches a second place in another section: it failed when the pointer was removed from the delivery plan skill's step for an existing issue, its grouping rules, its checklist, or the Core Rule |
| C5 | walkthrough | ran at f4e315b9: after `uv run wfctl install-skills --agent claude`, the clause is in the installed `opening-a-change` under `.agents/` and `.claude/`, the installed digest allows an accepted gap, and the installed `speckit.specify` command gives the condition with the tracker reminder |
| C6 | tests/test_closing_an_issue.py::test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted, for delivery-assessment, end-session, issue-grouping-sub-features, linked-issue-check, and after-each-push, for O4 | can't fail before: the wording was already there. Removing the condition, the accepted gap, or the pointer from each place failed it at f4e315b9; passes at f4e315b9 |
| C7 | tests/test_closing_an_issue.py::test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted, for digest and delivery-plan-skill, for O4 | failed at c945239b: `AssertionError: wfctl/agents/skills/opening-a-change/digest.md no longer says: only on evidence or a maintainer-accepted gap, else "Part of"` and the same for the delivery plan skill; passes at f4e315b9 |
| C8 | tests/test_closing_an_issue.py::test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted, for issue-grouping-core-rule, delivery-plan-checklist, and specify-reminder, for O4 | failed at 751e0b72: `AssertionError: ... no longer says: When a PR opens, \`opening-a-change\` Step 4 decides ...` for the first two, and `AssertionError: speckit.specify.md has no '## When you remind the user about the tracker'` for the third, since the command held no such instruction. The clause on what `end-session` does when nobody answers failed at 04da98da; passes at f4e315b9 |
| C9 | tests/test_closing_an_issue.py::test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted, for delivery-plan-existing-issue, and tests/test_closing_an_issue.py::test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition, for O4 | failed at 2d5109c8: `AssertionError: assert not ['skills/speckit-delivery-plan/SKILL.md: Process (7 Steps)']`; passes at f4e315b9 |
| C10 | tests/test_closing_an_issue.py::test_the_digest_lets_the_template_decide_which_section_to_leave_out, tests/test_closing_an_issue.py::test_the_tracker_reminder_doesnt_say_every_unattended_run_closes_the_issue, and the second sentence of delivery-plan-existing-issue, for O4 | the first two were written after their fix in ba8febf0, so putting each old wording back failed them at f4e315b9. The third failed at eaf1f83a: `AssertionError: ... no longer says: If the existing issue covers more work, ...`; passes at f4e315b9. The shipped-files test now needs both halves of the condition, and it failed at f4e315b9 on a section that left out the accepted gap |

The places in C6, C7, and C8 come from reading every line under `wfctl/agents/` and `wfctl/specify/` that mentions closing or reconciling. That search missed the place in C9, so the shipped-files test now reads each section. Run on 8583f5b3, it names every place in C7 - C9 that the reviews reported, except two: the specify step's reminder, which uses none of the words it looks for, and the delivery plan skill's grouping rules, which pointed to Step 4 for the issue and left out the epic. The table covers both.

Two existing tests changed for O4 in c945239b. `test_the_digest_repeats_the_evidence_condition`, now `test_the_digest_asks_for_a_reread_and_for_no_bare_closing_keyword`, expected "Close the issue only on evidence, else "Part of"", which C7 replaces with the text that allows an accepted gap. `test_end_session_recommends_closing_an_issue_only_on_evidence` was removed, since C6 checks the same sentence in full.

### Gaps

None. The change edits skill text, adds tests, and adds a release note.

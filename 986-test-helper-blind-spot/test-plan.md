# Test plan: Finish #986 with no new planning rule

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 4de6545e5702da35b0acb2e42c6cc49b68033028 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The rubric is under
`wfctl/agents/`, so the change doesn't qualify for the policy's exemption, and
its test is committed failing before the edit. The author also runs
`uv run wfctl install-skills` and checks the installed file, as the policy asks.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | For the synthetic route, the report compares what the test helper supplies with what the application supplies, names the behavior that depends on it, and plans a check through the assembled application | walkthrough | planned | C2, C3 |
| O2 | AC2 | With the application's setup removed, the assembled check fails and the isolated tests pass. With the setup restored, both pass | walkthrough | planned | C2 |
| O3 | AC3 | For a route an existing test already reaches through the application, the report cites that test and adds none | walkthrough | planned | C2, C3 |
| O4 | Q1 answered (maintainer, chat 2026-12-28) | The post-code rubric doesn't tell the reviewer to use a list from #986, and still tells them to look for unchanged code that calls or reads what the change modifies | unit | planned | C1 |
| O5 | Q1 answered (maintainer, chat 2026-12-28) | The committed report keeps the research and its limitations: the void run and why, 5 valid runs on 2 cases with 2 for the unchanged reader, the author grading its own runs, the easier helper case and the installed wfctl that had the fix, no run that updated an existing plan, no measure of written tests or delivery time, and evidence from wfctl only | walkthrough | planned | C3 |
| O6 | AC3 ("Feed any remaining gap into #1147"), E1 answered (maintainer, chat 2026-12-28) | #1147 has a comment that names both remaining gaps, says how the second relates to #1320, and names the report | walkthrough | planned | C4 |
| O7 | Q1 answered (maintainer, chat 2026-12-28) | The deleted sentence is the only change under `wfctl/agents/`, so no planning rule is added | walkthrough | planned | C3 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new, in tests/test_testing_review_post_code.py: the whole text of dimension 1 item 3 in the rubric equals the instruction to look for unchanged code that calls or reads what the change modifies and to report a missing one, with nothing after it | O4 | yes |
| C2 | walkthrough: copy the example app from the source the report carries under finding 1, and run it with each setup line removed and then restored. With `request_context` removed, only the check through `create_app` fails. With `session_per_request` removed, the existing `/invoices` test fails and its isolated test passes. The report's table matches the run | O1, O2, O3 | |
| C3 | walkthrough: read the committed report for the comparison, the planned check, the cited control, and each limitation O5 lists. Then read `git diff origin/main...HEAD -- wfctl/agents/`, which shows only the deleted sentence. Then run `uv run wfctl install-skills` and read the installed `post-code-rubric.md`, whose item 3 matches C1's text | O1, O3, O5, O7 | |
| C4 | walkthrough: read the comment on #1147 for both remaining gaps, the relationship to #1320, and the report's path | O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: it compares the whole item, so the deferral reworded without the issue number fails too |
| P2 silence reads as success | C1: the reviewer's own search has to still be there, so deleting the whole item fails |
| P3 presence stands in for the condition | C2: a test that sends a real request can still supply the setup itself, so the example has one and shows it passing |
| P4 two components disagree | no: `test-planning` never mentioned the list, so removing the sentence leaves the planner and the reviewer consistent |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step, command, or option changes |
| P8 second host behaves like the first | no: the text is the same on every host |
| P9 install leaves state behind | no: `install-skills` overwrites the one file |
| P10 hand-edited value crashes | no: nothing is parsed |
| P11 instructions contradict the code | C1: the sentence promises a list that no plan will have |

## Escalations

- E1  AC3 asks for the remaining gap to reach #1147, and no source says whether
      this session may comment there, since another session owns that issue.
      Decides: maintainer. Held: the report names the gap for #1147, the comment
      is drafted, and nothing is posted.

## Assumptions

- The example app stands in for a real one. Two replays from #1038 in the report
  show the same gap in wfctl's own code.

## Completion criteria

- C1 fails on the rubric before the edit and passes after it.
- C2, C3, and C4 have run at the final code.
- E1 is answered.
- `wfctl verify` passes.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) cf25841fe9fab1722eb15775dc82d10ba6584ded on 2026-12-28T02:42Z

## Open clarifications

- Q1 answered: maintainer: finish #986 with no new planning rule, delete the review line that waits on it, keep the research report and its limitations, and move the late rule change question to a separate research issue, #1421 (chat, 2026-12-28)
- E1 answered: maintainer: post the drafted comment on #1147 covering both remaining gaps, including the relationship to #1320 (chat, 2026-12-28)

## Implementation

Coverage: no Python under `wfctl/` changed, so there are no changed lines to measure

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_testing_review_post_code.py::test_the_reviewer_looks_for_unchanged_readers_without_waiting_for_a_list | failed at 4a7e14ed: `AssertionError: assert 'Read the dif...ing your own.' == 'Read the dif...ing scenario.'`; passes at 313a9346 |
| C2 | walkthrough, from the source in the committed report | ran at f53269ab: intact 6 passed; `request_context` removed 1 failed, 5 passed, the failure in test_account_assembled.py; restored 6 passed; `session_per_request` removed 1 failed, 5 passed, the failure in test_invoices_existing.py; restored 6 passed. The report's table matches |
| C3 | walkthrough, reading the report, the diff, and the installed rubric | ran at f53269ab: the report has the comparison, the planned check, the control, and each limitation O5 lists; the only change under `wfctl/agents/` is the deleted sentence; the installed rubric's item 3 matches C1 and has no `#986` |
| C4 | walkthrough, reading the posted comment | ran at f53269ab: https://github.com/aamarin/wfctl/issues/1147#issuecomment-8139042608 names both remaining gaps, says #1320 covers the live check, and names the report |

Both walkthroughs first ran at 7716a2ca, and ran again after the report's corrections in f53269ab.

### Gaps

None. The change deletes one sentence and adds a test, a report, and a release note.

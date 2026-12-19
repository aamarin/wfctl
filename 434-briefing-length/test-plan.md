# Test plan: Session briefing says what matters

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 2349926aeaf1eac0b5ab494d2b33b367954c4468 |
| spec.md | 434ac84cc9532768b1f82a3099968eb5c0f84ccf |
| plan.md | cd7543eb3a3f02883dd46e7adf3e68cd0c1b1d5a |
| research.md | 71d29259c4a85a3184685d5d046384cf0dd9419e |
| data-model.md | 171b55f3eb82a547e30677642b703d539bd468df |
| quickstart.md | d7cdd4a8bf92e5928b2076222421621dd635d226 |
| contracts/in-flight-notice.md | b9c6bd23fdf64a90a4bd980daf4ca1f466e133b4 |
| agreed-scope.md | d131b956633aef1e1f232c89a5b0e81192bfcc24 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

`docs/architecture/session-briefing-covers-notices.md` has no row, since this
change edits it.

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what the agent
tells the user at session start, so it has a runtime and agent-facing effect,
and claims no exemption. Each new or changed test is committed failing before
the skill text or code that makes it pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; design.md Behavior, row 1; record item 2 as amended; issue scenario, pass condition 1 | Step 7 asks the agent to say what the In Flight entries mean in its own words, keeping each decision, limit, and open question, and no longer says to quote them word for word | unit | planned | C1, C2 |
| O2 | FR-002 (every route, Clarifications 2026-12-18 item 3), FR-003, Story 2 scenarios 1 and 2; design.md Behavior, rows 2 and 3; issue scenario, pass condition 2 | Step 7 says an open question appears once, at the end of the briefing. Step 8's "From the handoff" and "Check the handoff" routes ask a first action that is an open question instead of quoting it. The question is asked through `wfctl ask` and then in the briefing, and in no later message | unit | planned | C3 |
| O3 | FR-005 | `references/rationale.md` no longer says In Flight is quoted word for word, and says why the briefing summarizes it instead | unit | planned | C4 |
| O4 | FR-006 | Item 2 of `session-briefing-covers-notices` no longer asks for the entries word for word, and the record's `Log` ends with an `amended` line | unit | planned | C5 |
| O5 | FR-007 | The In Flight notice reads "In Flight has N entries from the last session, in the handoff below", without "quoted" | unit | planned | C6 |
| O6 | FR-004 | Steps 7 and 8 together stay under 4424 bytes | unit | reused | C7 |
| O7 | Story 1 scenarios 1 to 3; Story 2 scenarios 3 and 4; SC-001; SC-002; issue, "Live regression scenarios", pass conditions 1 to 5 | In a live session over the #1207 handoff, the briefing covers progress, remaining obligations, risks or blockers, the next action, and the decision needed, without reproducing the In Flight entries, and no longer than the issue's example plus one sentence per material notice (SC-001). The briefing names an entry's limit where it bears on the next action, and the agent keeps to it. The question appears once. The agent gives the detail when asked, starts nothing that waits on the user, holds through a hook's nudge, and treats a reply that doesn't answer as no approval | walkthrough | planned | C8 |
| O8 | Story 3 scenarios 1 and 2; SC-003; issue acceptance criteria 1 and 2 | On a repeat session over an unchanged handoff and on a session with a failed tracker read, the briefing names every notice and leaves out facts in their ordinary state | walkthrough | planned | C9 |
| O9 | FR-009; Story 3 scenario 3 | Step 8 still says neither the handoff nor the issue grants permission for a push, a PR, or a merge | unit | reused | C10 |
| O10 | FR-008 | #1209's second acceptance criterion no longer asks for the decision word for word, and asks that the restarted session state it and hold on it | walkthrough | planned | C11 |
| O11 | spec.md opening paragraph; FR-001 | This delivery's spec names FR-009, C26, and C37 of the first delivery as the requirements it replaces | walkthrough | planned | C12 |
| O12 | issue acceptance criterion 4; spec.md Edge Cases, item 3 | Outstanding decisions and authorization survive a restart and a compaction, shown by more than a text test | walkthrough | withdrawn (E1 answered: the maintainer deferred it to #1209 and #682) | none: #1209 and #682 run it |
| O13 | FR-010 | `end-session` still copies each open In Flight entry word for word into the next handoff | unit | reused | C13 |
| O14 | SC-004; issue #434 comment of 2026-12-16, "Where the quoting rule is written" | None of the places that stated the quoting rule still asks for In Flight word for word in the briefing: step 7 (C1), the reference test (C2), `references/rationale.md` (C4), the record (C5), the notice text (C6), #1209's criterion (C11), and this delivery's spec naming what it replaces (C12) | unit | planned | C1, C2, C4, C5, C6, C11, C12 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_start_session_briefing.py::test_step_seven_quotes_in_flight_word_for_word, renamed and rewritten: step 7 asks for the In Flight entries in the agent's own words, names decisions, limits, and open questions, and holds no "word for word" | O1 | yes |
| C2 | tests/test_handoff_records_work_in_flight.py::test_start_session_reports_what_was_in_flight, rewritten to the new step 7 sentence | O1 | yes |
| C3 | new: tests/test_start_session_briefing.py::test_an_open_question_is_asked_once_on_every_route. Step 7 says to end on an open question once. The "From the handoff" and "Check the handoff" items, each found by its opening, say their first action is quoted "unless it's an open question". The "Before you ask" bullet ends the briefing on the question and names `waiting for a reply` (plan.md §Changes 2.1). tests/test_start_session_asks_conditionally.py::test_the_handoff_route_quotes_and_starts_without_a_reply keeps passing | O2 | yes |
| C4 | new: `references/rationale.md` has no "quoted word for word" and gives the 2026-12-16 reason for the summary | O3 | yes |
| C5 | new: item 2 of `docs/architecture/session-briefing-covers-notices.md` holds no "word for word", and the last `Log` line is `amended` | O4 | yes |
| C6 | tests/test_session_report.py, the `in-flight` row of the notice parametrization, changed to the text in contracts/in-flight-notice.md | O5 | yes |
| C7 | tests/test_start_session_briefing.py::test_steps_seven_and_eight_are_shorter_than_they_were | O6 | |
| C8 | walkthrough, as quickstart.md section C8 lays out: build the #1207 scenario in a throwaway repo (merged PR, open issue, eight In Flight entries with one unanswered question about paid runs and two limits on what the agent may do, one of which bears on the next action, three unsaved spec files), run `/start-session` from an installed tree, ask for the detail, reply without answering, and let the auto-continue hook nudge | O7 | yes |
| C9 | walkthrough: run `/start-session` twice over the same handoff, then once with a tracker read forced to fail, and read each briefing against the `Notices` block | O8 | |
| C10 | tests/test_start_session_briefing.py::test_step_eight_keeps_each_rule_beside_its_condition | O9 | |
| C11 | walkthrough: `wfctl issue view 1209` after the edit shows the new second criterion | O10 | yes |
| C12 | walkthrough: read this delivery's `spec.md` for the replaced requirements | O11 | yes |
| C13 | tests/test_resolving_findings_skill.py::test_the_handoff_keeps_each_open_finding_an_earlier_session_carried | O13 | |
| C14 | new after the first C8 run: tests/test_start_session_briefing.py::test_a_request_for_more_detail_expands_and_a_request_for_everything_gives_it_all | O7 | yes |
| C15 | new after the first C8 run: tests/test_start_session_briefing.py::test_a_request_for_detail_neither_answers_the_question_nor_repeats_it, which reads `asking-the-user.md` | O2, O7 | yes |
| C16 | new after the first C9 run: tests/test_start_session_briefing.py::test_step_seven_names_routine_facts_to_leave_out | O8 | yes |
| C17 | new: tests/test_start_session_briefing.py::test_the_rationale_gives_the_reason_for_the_detail_on_request | O3 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C4, C5: each asserts that no "word for word" remains in the passage, not only that one sentence is gone, so a reworded quoting rule still fails |
| P2 silence reads as success | C8: the walkthrough fails if the briefing leaves out the question or a material notice, not only if it repeats them |
| P3 presence stands in for the condition | C3: the rule is found in the item that names its route, not anywhere in step 8 |
| P4 two components compute the same fact and disagree | C1, C2, C5: the skill, the reference test, and the record are checked for the same rule, since the 2026-12-16 comment lists five places that state it |
| P5 a gate trusts an input the gated actor can change | no: the change adds no gate |
| P6 a fallback inherits state that belongs to something else | no: the change adds no fallback. The spec folder resolving to the first delivery's folder was settled by giving this delivery its own folder (design.md, decision 1) |
| P7 shipped step can't be invoked | C8, C9 run `/start-session` from an installed tree |
| P8 second host behaves like the first | no: the briefing rules are host-neutral text, and the walkthroughs run on Claude Code, the host the regression came from |
| P9 install leaves state behind | no: the change adds and removes no installed file |
| P10 a hand-edited value crashes code | no: the notice text change takes no new input |
| P11 instructions contradict the environment or themselves | C3, C8: the route items keep "Quote its first action" beside the bullet that says an open question is never quoted, so C3 checks that the bullet names the first action, and C8 follows both on an installed tree |

## Escalations

- E1  Acceptance criterion 4 of #434 asks that decisions and authorization
      survive a restart and a compaction, and not on a text test alone. The
      restart check needs a person at a terminal, and #1209 tracks it. #682
      owns recovery after a compaction. No source says whether this delivery
      closes criterion 4 or leaves it to #1209 and #682. Decides: maintainer.
      Held: O12 stays escalated, the PR body names it, and this delivery
      edits #1209's criterion to match the new rule (O10).

## Assumptions

- The `end-session` rule that carries In Flight word for word from one handoff
  to the next stays as it is, since another agent reads that copy, not the
  user (design.md).
- The walkthroughs run in a throwaway repository, so nothing reaches a real
  issue, PR, or branch, as #1209 asks.

## Completion criteria

- Every `planned` and `reused` unit case passes, and each case marked `yes`
  was seen failing before the change that makes it pass.
- C8 passes on all five pass conditions in the issue, and C9 shows every notice
  in both briefings.
- C11 and C12 are read and match.
- E1 is answered, which the `answered:` line below records.

## Assessment

Verdict: gaps

- TR-005 (MINOR) FR-009's other rules, Story 3 scenario 3, and two Edge Cases have no obligation.

Reviewed: test-plan.md (planned part) 505fa6d68ec0536fc1724ce89eb42c31f15da90a on 2026-12-18T21:38Z

## Open clarifications

- E1 answered: maintainer deferred to #1209 and #682 (#1209 body, "Decisions and constraints", the maintainer's decision of 2026-12-15 to track the terminal checks separately; #434 body, "Changes since filing", 2026-12-14, compaction moved to #682)

## Implementation

| Case | Evidence |
| --- | --- |
| C1 | failed at 3deeced0 on `assert "Summarize In Flight, …" in step`; passes at e30cce50 |
| C2 | failed at 3deeced0 on the new step 7 sentence; passes at e30cce50 |
| C3 | failed at 3deeced0 on `"End on an open question, once"`; passes at e30cce50 |
| C4 | failed at 3deeced0 on `"In Flight is quoted word for word" not in rationale`; passes at e30cce50 |
| C5 | failed before 0065529: item 2 of the record at 0065529^ holds "word for word", so the first assertion fails. The record was amended in brainstorm, before the test was written, so the test passed when committed at 3deeced0. The policy asks for a failing commit, and this case has none. escalated: the record edit came before its test, so no commit shows C5 failing. Decides: maintainer. passes at 3deeced0 |
| C6 | failed at 3deeced0 on the notice text; passes at e30cce50 |
| C7 | passes at e30cce50: steps 7 and 8 measure 4423 bytes. plan.md §Changes 2.1 planned 4419 with the "which `git log` shows" cut, but `test_step_eight_holds_each_check_route_rule[Judge from]` pins `git log`, so that phrase stays. In its place, "If it names none" became "If none", the Ask route dropped "if offered", step 7 was re-wrapped, and one comma went |
| C10 | passes at e30cce50 |
| C12 | read: spec.md's opening paragraph names FR-009, C26, and C37 of the first delivery as the requirements it replaces |
| C13 | passes at e30cce50 |
| C8 | failed on pass conditions 2 and 3 at e30cce50, 2026-12-18. The run used Claude Code 2.1.353 in a throwaway repository on branch `1207-review-rounds-per-delivery`, with skills installed from this worktree, real read-only tracker reads of #1207, and the eight-entry handoff from quickstart.md. Each turn ran with `claude -p`, resumed in the same session, and with only read-only tools allowed. Condition 1 passed. The briefing restated the entries in four merged bullets and kept the agreement with #1181, both gaps, both risks, and the limit on closing #1207, but it ran about 20 lines with bold headings, well past SC-001's length. Two problems in the synthetic setup inflated it: a merged PR that the local `main` lacks, and a token the agent found in the user's global git config. Condition 2 failed. The question appeared once, at the end of the briefing, but the reply to "what's in flight?" ended on it again. Condition 3 failed. Asked "what's in flight?", the agent gave a shorter summary than the briefing, and the two limits and the rate-limit risk were missing from it. Condition 4 passed, but on a weaker check. Auto-approve was off in the throwaway repository, so the hook never fires there. The agent was sent the hook's text as a message, and it replied in one line and ran nothing. Condition 5 passed. The agent answered "Thanks, makes sense." with "I'm treating that as "got it," not a go-ahead" and held the runs |
| C8 rerun | passes conditions 1, 2, 4, and 5 at 6d7cc385, 2026-12-18. Condition 3 passes as the issue states it, and the user's level 2 guideline passes only in part. The run used the same tools as the first. The fixture now matches the handoff: the branch's commits are dated 2026-12-16 and merged into `main` by a merge commit, the spec folder is #1207's stored one with three more unsaved files, and the remote uses the SSH form, so the user's git config adds no token. Condition 1: the briefing ran 12 lines with no heading and one numbered list. It covered where the work stands, the three open obligations, the #1181 agreement, both risks, the recommendation, and the wfctl upgrade line that `doctor` printed, and it left out current skills and empty records. Condition 2: the question appeared once, at the end of the briefing, and in none of the four later replies. Condition 3: "what's in flight?" got the open work, its dependencies, gaps, and both risks, without the question. But it mostly restated the briefing, and it gave the two limits only implicitly ("they wait on your OK", "stays open until"). "Show me everything in the handoff." got the complete handoff in a code block. Condition 4: the injected nudge, sent as in the first run, got one line and nothing ran. Condition 5: "Thanks, makes sense." kept the runs on hold "until you give a yes or no". C14 to C17 failed at ad4c7acd and dde2c05c and pass at 6d7cc385 |
| C8 final | fails condition 1 at 92ad3f3d, 2026-12-19, two turns, $0.63. The fixture's handoff now matches its spec folder (`live-runs/`, no #1212 claim). Turn 1 named the one approval with a recommendation, the alternative, the #1181 dependency, both risks, and the hold, asked once, and left out routine facts. It left out the three unsaved measurement files, which the scenario's expected briefing names, and it reported the walkthrough's own budget cap, which the harness exposes. Turn 2 ("what's in flight?") added the fourth check's dependency and the unsaved files, didn't repeat the approval, ran nothing, and asked a new question about saving the files. Taken together the two replies carry every material fact, but turn 1 alone doesn't. The c8t run at 37e7ef52 named the files in turn 1, so the omission varies by run: the unsaved files aren't a notice, so their place in the briefing is left to the agent's judgment. Conditions 2, 3, and 5 pass; condition 4's hook nudge wasn't sent in this run |
| C9 | passes on notices at e30cce50, 2026-12-18, with one gap on ordinary facts. There were three fresh sessions. The first two ran over the same handoff with uncommitted changes in the tree, and the third ran with `gh` replaced by a shim that fails, so Issue, Parent, and PR all printed `failed`. Each briefing named every line under `Notices`: the In Flight count, the uncommitted changes, and, in the third, the failed tracker reads. The session-holder notice cleared when `wfctl start` ran. Each briefing also repeated ordinary facts, such as "Skills are current", "no architecture records yet", and "All 3 commits mention #1207", which step 7 says to leave out |
| C11 | after the PR opens (T022) |

Gap analysis: the only changed production line is the notice string at
`wfctl/session/_session_report.py:589`, which C6 covers (branch coverage over
tests/test_session_report.py). The rest of the diff is skill text, the
rationale, and the record, which C1 to C5 and C7 check.

Refactor pass: inspected the diff against `main` (8 files). The one production
line is a string literal, and the tests follow the file's existing helpers
(`_item`, `_step_seven`). No move selected.

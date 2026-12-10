# Test plan: The session restart runs the command it sends, or says why it can't

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 30fc795e93875b871cb7c4ed8e2179cea5114f41 |
| spec.md | 53975baff3bbf6b45284984e2991662c105065fc |
| plan.md | cecbff1c0264d6a7d30009e89e1a82f6ba505352 |
| research.md | 8776f5df1e9139b9d7efa66d929f5a3f26a37f85 |
| data-model.md | e8f7a31a790b3b87961ddd1e54865b6e5a74be84 |
| quickstart.md | 533ec73af0045169f314432213ce606b335d70e1 |
| contracts/restart-notices.md | 68292328543f45700b10f60a3a8cce953aec2adf |
| issue #1107 | eb0bd3c07d449a6469f66b09dc4d3dc7dd20341a |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/design/1107-restart-checks-end-refusal-first.md | 997597596082b6131066caf6311ba5bfac042645 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each new behavior commits a failing test before the code that makes it pass.
No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002; US1 scenario 1 | Over the threshold with no restart under way, a holder relation of `"other"` decides `hold-session`, and the decision sends nothing | unit | planned | C1 |
| O2 | FR-001; US1 scenarios 2 and 3 | A holder relation of `"none"` decides `hold-session` the same way | unit | planned | C1 |
| O3 | FR-005; US1 scenario 5 | A holder relation of `"self"` or `"unknown"` decides `end`, as before the change | unit | planned | C2 |
| O4 | FR-003; US1 scenario 4 | A second reply end over the threshold after `hold-session`, while `wfctl end` still refuses, decides nothing | unit | planned | C3 |
| O5 | FR-004; SC-004; data-model.md, Holder relation | For `none` and `other`, `wfctl end` exits 1 and the hook decides `hold-session`. For `self` and `unknown`, `wfctl end` records a stop and the hook decides `end` | integration | planned | C4 |
| O6 | FR-001, FR-005; record, Decision; US1 scenarios 2, 3, 5 | The hook computes the relation from `WFCTL_SESSION_ID`, then `CLAUDE_CODE_SESSION_ID` under `WFCTL_AGENT=claude`, never from the payload's `session_id`. It decides `hold-session` for another holder, for no `start`, and after this conversation's own `end`, and spawns a worker for a matching identity and for no identity | integration | planned | C5 |
| O7 | FR-002; US1 scenario 1 | The `hold-session` notice is the state 2 string, a `systemMessage`, and names `/start-session`, `/end-session restart`, and `/clear` | unit | planned | C1, C5 |
| O8 | FR-007; US3 scenario 1 | The `hold` notice is the state 3 string and names `/end-session restart` then `/clear` | unit | planned | C6 |
| O9 | FR-006 | For each of `/end-session restart`, `/clear`, and `/start-session`, the worker runs `workmux send <handle>` with the text in its arguments, and runs no program other than `workmux`. The exact arguments are written into the case once C8 picks the delivery | unit | planned | C7 |
| O10 | FR-006; US2 scenarios 1 and 2; SC-002 | A real Claude Code pane that has `/start-session` installed runs exactly `/end-session restart`, and after the recorded stop runs exactly `/clear` then `/start-session`, in 5 out of 5 full restart cycles | walkthrough | planned | C8 |
| O11 | US1 independent test; spec Assumptions | In a real pane, a conversation that didn't start the branch shows the state 2 notice and gets no `/end-session restart` | walkthrough | planned | C9 |
| O12 | FR-006 | The restart still sends nothing outside `workmux send`, and records each send in order with its exit | unit | reused | C10 |
| O13 | FR-008, FR-009 | On the `end` and `hold-session` paths, the hook appends no `start` or `end` event and runs no subprocess except the `workmux list` handle lookup | integration | planned | C5 |
| O14 | FR-010; spec Clarifications 2026-12-09, first answer | With no session open and subagents out, `decide` returns `hold-session`, not `hold-children` | unit | planned | C11 |
| O15 | spec Edge Cases; data-model.md, State transitions | After `hold-session`, once the relation reads `self`, the next reply end over the threshold decides `end` | unit | planned | C12 |
| O16 | contracts/restart-notices.md, `wfctl end` | `wfctl end` keeps `_NO_SESSION` for `none` and `_HELD_ELSEWHERE` for `other`, both with exit 1, and doesn't take the branch over | integration | planned | C13, C14 |
| O17 | SC-003 | Every hold the restart can reach shows a notice naming at least one command the user types | unit | planned | C1, C6, C15 |
| O18 | test-planning P11; testing-policy.md, `wfctl/agents/` rule | `end-session`'s "When the input is `restart`" section agrees with the contract's notices and texts. If the branch edits it, `uv run wfctl install-skills` runs and the restart section is exercised | walkthrough | planned | C16 |
| O19 | FR-002, FR-003; SC-001 | Two reply ends in a row over the threshold, with the relation still refused, print the notice once and append one `hold-session` event | integration | planned | C5 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `decide` over the threshold, with `find_holder` returning `"other"` (another holder, and this conversation after its own `end`) and `"none"` (parametrized), returns `hold-session` with no texts, and `message` returns the state 2 string | O1, O2, O7 | yes |
| C2 | new: `decide` with `find_holder` returning `"self"` and `"unknown"` (parametrized) returns `end` with `/end-session restart` as its text | O3 | |
| C3 | new: after a recorded `hold-session` decision for the session, the next reply end over the threshold decides nothing | O4 | yes |
| C4 | new: for each relation, a real event log built for it (no `start`; `start` by another identity; `start` by this identity; `start` with no identity presented), asserting the expected values from data-model.md: `wfctl end` exits 1 for `none` and `other` and 0 for `self` and `unknown`, and `decide` with the same relation returns `hold-session` for the first two and `end` for the other two | O5 | yes |
| C5 | new, parametrized `run_hook` over one state folder with fakes for `spawn` and the handle lookup, recording every subprocess call and every appended event. Rows: `WFCTL_SESSION_ID=B` against holder A with payload `session_id` A; no `start`; this identity's `start` then its own `end`; `WFCTL_SESSION_ID` matching the holder; no identity variable set; `CLAUDE_CODE_SESSION_ID` matching under `WFCTL_AGENT=claude`. The first three print the state 2 `systemMessage`, spawn nothing, and on a second call print nothing and append no second `hold-session`. The last three spawn a worker with `/end-session restart`. No row appends a `start` or `end` event | O6, O7, O13, O19 | yes |
| C6 | new: `message` for a `hold` decision returns the state 3 string | O8, O17 | yes |
| C7 | new: against the fake `workmux` in `tests/test_restart_send.py`, a plan with the three texts produces three calls, each starting `send <handle>` and carrying its text, and nothing else runs. The delivery's exact arguments are added once C8 picks it | O9 | yes |
| C8 | walkthrough: a scratch tmux pane running Claude Code with `/start-session` installed and a low `WFCTL_RESTART_THRESHOLD`. Five full restart cycles through each candidate delivery, recording what the pane ran for the end text and then for `/clear` and `/start-session` | O10 | |
| C9 | walkthrough: the same pane, in a conversation that didn't run `wfctl start` on the branch, crossing the threshold | O11 | |
| C10 | tests/test_restart_send.py::test_each_send_is_recorded_in_order_with_its_exit | O12 | |
| C11 | new: `decide` with `find_holder` returning `"other"` and `find_children` returning one child returns `hold-session` | O14 | yes |
| C12 | new: with a recorded `hold-session` and `find_holder` now returning `"self"`, `decide` returns `end` | O15 | yes |
| C13 | tests/test_session_is_open.py::test_end_refuses_rather_than_taking_over | O16 | |
| C14 | new: `wfctl end` with no `start` prints `_NO_SESSION`, and with another holder prints `_HELD_ELSEWHERE`, each with exit 1 | O16 | |
| C15 | tests/test_restart_decide.py::test_the_children_hold_names_the_escape_hatch_and_no_agent_id | O17 | |
| C16 | walkthrough: read `wfctl/agents/skills/end-session/SKILL.md` § "When the input is `restart`" against `contracts/restart-notices.md` and the delivery C8 picks. If the branch edits the skill, run `uv run wfctl install-skills` and exercise `/end-session restart` in a pane | O18 | |

Existing tests the change edits, so a reader can tell an update from a weakened assertion:

1. `tests/test_restart_decide.py::test_each_reporting_decision_has_its_contract_text`: the `hold` string changes to the state 3 string (O8).
2. `tests/test_restart_hook_cli.py::test_each_report_is_one_system_message_and_starts_nothing`: its `hold` row changes the same way (O8).
3. The `decide` calls in `tests/test_restart_decide.py` gain a `find_holder` argument returning `"self"`, which keeps their expected decisions (O3).
4. C10 asserts the text at `argv[2]`. If C8 picks a delivery that moves it, C10 changes to find the text in the arguments, and O12 becomes `planned`.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C8: the slash-command menu completing typed text is the alternate form the send must survive |
| P2 silence reads as success | C1, C6: each hold returns a notice rather than nothing |
| P3 presence stands in for the condition | no: nothing reads a file's presence or a count |
| P4 two components disagree | C4, C5: the hook and `wfctl end` read the same predicate and the same identity. C11: the subagent hold doesn't name a command `wfctl end` would refuse |
| P5 gate trusts an input the actor can change | no: the check only declines to send, and `wfctl end` still makes its own refusal |
| P6 fallback inherits another's state | C2: an `"unknown"` identity falls back to today's restart and not to a hold |
| P7 shipped step can't be invoked | C9: the notice names commands the user runs in that pane |
| P8 second host behaves like the first | C2: on a host with no session variable the relation reads `"unknown"`, and the restart runs as before. Codex and Copilot panes are #386 |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: `session_open_for` already skips malformed event lines, and `hook_main` exits 0 on every path |
| P11 instructions contradict the code | C16: `end-session`'s restart section is read against the contract's notices and the chosen delivery |

## Escalations

- E1  The sources didn't say which notice wins when another conversation holds
      the branch and this conversation also has subagents out. Decides:
      maintainer. Held: O14 tests the answer clarify derived (spec
      Clarifications, first answer) until the maintainer confirms it at the PR.
- E2  If no delivery inside `workmux send` keeps the menu out (C8), the PR ships
      User Stories 1 and 3 and references #1107 (spec Clarifications, second
      answer). Whether that's acceptable is the maintainer's decision at the PR.
      Decides: maintainer. Held: O9 and O10 stay planned until C8 runs.

## Assumptions

- The fake `workmux` in `tests/test_restart_send.py` records the full argument
  list, so C7 can assert the delivery without a pane.
- A scratch tmux pane running Claude Code is available to the implementing
  agent. This session's first attempt to start one was denied by the host, so
  C8 and C9 may need the user to run them.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing
  before its code.
- C8 and C9 ran, and their results are recorded under `Implementation`.
- E1 and E2 are answered, or the maintainer defers each to an issue.

## Assessment

Verdict: gaps

- TR-010 (MAJOR) No C5 row for a branch with no state folder, where `run_hook` returns before any notice. Decides: maintainer.
- TR-011 (MINOR) C7 is marked failing before, but its assertions pass on today's sender.
- TR-012 (MINOR) O13's subprocess exception omits the hook's `git rev-parse` call.
- TR-013 (MINOR) C4's `unknown` row omits a recorded holder with no identity.

Reviewed: test-plan.md (planned part) 64a4f3196dc42cd9fa0f635133db7da3e76e7e7f on 2026-12-09T21:24Z

## Open clarifications

- Q1  TR-010 and PR-014: if the branch has no wfctl state folder at all,
      `run_hook` returns before deciding, so no notice shows, which is today's
      deliberate behavior (the comment in `run_hook` says nothing is the only
      answer that can't repeat). No source says whether US1 scenario 2 covers
      that case or only a state folder with no `start`. Asked in
      `testing-review.md` and `plan-review.md` on 2026-12-09. Decides:
      maintainer. Until then, the hook keeps returning nothing there.

## Implementation

Coverage: branch, `pytest --cov=wfctl.session._restart --cov=wfctl.session._session --cov-branch` on `tests/test_restart_decide.py`, `tests/test_restart_hook_cli.py`, `tests/test_session_is_open.py`, and `tests/test_restart_send.py`, read against `git diff -U0` of `wfctl/` from the merge base

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_restart_decide.py::test_a_conversation_end_would_refuse_gets_a_notice_and_nothing_typed | failed at 0ce1bfa5: `TypeError` from the new `find_holder` argument, not an assertion; no failure about the behavior at 0ce1bfa5; escalated: the test was written first and committed failing, but no stub let it fail on the decision. C5 shows the same `other` and `none` holds failing on an assertion through `run_hook`. Decides: maintainer; passes at c331c057 |
| C2 | tests/test_restart_decide.py::test_a_conversation_end_would_accept_restarts_as_before | can't fail before: shows behavior the change keeps for `self` and `unknown`; it failed at 0ce1bfa5 only on the `TypeError` C1 names; passes at c331c057 |
| C3 | tests/test_restart_decide.py::test_the_session_hold_is_said_once_while_end_still_refuses | failed at 0ce1bfa5: `TypeError` from the new argument, not an assertion; escalated as for C1. C5's second reply end shows the once-only notice failing on an assertion. Decides: maintainer; passes at c331c057 |
| C4 | tests/test_session_is_open.py::test_end_and_the_restart_hook_refuse_the_same_holder_states | failed at 0ce1bfa5: `ImportError: cannot import name 'end_refuses' from 'wfctl.session'`, not an assertion; no failure about the behavior at 0ce1bfa5; escalated: no stub was committed for `end_refuses`. Decides: maintainer. Its `unknown` row is a recorded `start` with no identity, which answers TR-013; passes at c331c057 |
| C5 | tests/test_restart_hook_cli.py::test_the_hook_reads_the_holder_the_way_end_will_and_holds_once | failed at 0ce1bfa5: `assert None is not None` on the first reply end for the `another-holder`, `no-start`, and `own-end` rows; passes at c331c057. Its subprocess check allows only `git -C`, which answers TR-012 |
| C6 | tests/test_restart_decide.py::test_each_reporting_decision_has_its_contract_text and tests/test_restart_hook_cli.py::test_each_report_is_one_system_message_and_starts_nothing[hold] | reused, changed for O8: the `hold` string `session restart held: /end-session recorded no stop — context not cleared` became the state 3 string; the hook row failed at 0ce1bfa5 on the string assertion; passes at c331c057 |
| C7 | not written: no delivery passed C8, so there are no new send arguments to pin (E2). Deferred to #1123 with T019 and T020. Decides: maintainer |
| C8 | walkthrough at 81067649, Claude Code 2.1.341, workmux 0.1.286 | With an empty input box, the plain `workmux send <handle> "/end-session restart"` ran `/end-session restart` 5 out of 5 times. With `/st` already in the box, the plain send and `workmux send --skill end-session restart` each arrived as `/st/end-session restart`. After an interrupt put the command back in the box, the next send arrived as `/end-session restart/end-session restart`. `workmux send` has no option to clear the box. No candidate keeps the box's earlier text out, so O10 isn't met and the delivery is filed as #1123 (E2). Each send was interrupted after the pane showed what it ran, so no `/clear` or `/start-session` cycle was run |
| C9 | walkthrough at 81067649, same pane | A conversation with no `start` on the branch crossed the threshold at 44916 tokens. The pane showed the state 2 notice word for word, `events.jsonl` recorded one `session-restart` with `decision: hold-session`, and no `session-restart-send` followed. This was the `none` relation; the `other` relation is covered by C5 |
| C10 | tests/test_restart_send.py::test_each_send_is_recorded_in_order_with_its_exit | reused, unchanged; passes at c331c057 |
| C11 | tests/test_restart_decide.py::test_the_session_hold_comes_before_the_children_hold | failed at 0ce1bfa5: `TypeError` from the new argument, not an assertion; escalated as for C1. Decides: maintainer; passes at c331c057 |
| C12 | tests/test_restart_decide.py::test_taking_the_branch_over_after_the_hold_lets_the_restart_begin | failed at 0ce1bfa5: `TypeError` from the new argument, not an assertion; escalated as for C1. Decides: maintainer; passes at c331c057 |
| C13 | tests/test_session_is_open.py::test_end_refuses_rather_than_taking_over | reused, unchanged; passes at c331c057 |
| C14 | tests/test_session_is_open.py::test_end_keeps_a_separate_refusal_for_each_state_it_refuses | can't fail before: pins both `wfctl end` messages, which the change keeps; passed at 0ce1bfa5 and passes at c331c057 |
| C15 | tests/test_restart_decide.py::test_the_children_hold_names_the_escape_hatch_and_no_agent_id | reused, unchanged; passes at c331c057 |
| C16 | walkthrough at 81067649 | The branch edits `end-session`'s restart section to name all three holds. `uv run wfctl install-skills` installed it, and `/end-session restart` sent to the scratch pane loaded the edited skill. The section agrees with the state 2 and state 3 strings in `contracts/restart-notices.md` |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| — | changed lines in `wfctl/session/_restart.py`, `wfctl/session/_session.py`, `wfctl/cli.py` | The analysis ran and found no changed line or branch without a test. Line 694 (`repo_root is None`) is uncovered but unchanged |

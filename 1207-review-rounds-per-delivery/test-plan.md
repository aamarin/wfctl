# Test plan: Review rounds per delivery

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 0e312245b46e283081a3d7ff4a648d72f6baabaa |
| spec.md | d4c84422b88e35c93d092e89f4aed81dc860913b |
| plan.md | 4ed2e6f3eef00b119a8621b769b208cb13b18513 |
| research.md | 5409aa139b0c40e4e5b1db034972ddba0af8b6f7 |
| data-model.md | d55051ec7e38ef17418903d5e3c9d9ae56e1670a |
| quickstart.md | 4de73160a6de64c4c751d92ba502fcad7245a4c6 |
| contracts/cli.md | ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8 |
| contracts/review-notes.md | 7dcc2105156ee4de8f765c322e012c6c865bcd50 |
| docs/architecture/delivery-rounds-follow-branch.md | 891dd625a8d8e10846e70896c404903cfdc5c8bc |
| docs/architecture/review-round-window.md | 467c830e281b97a95ac3269a7710961f964b97f1 |
| docs/architecture/agent-signs-off-at-round-cap.md | 225b04ad885d30b2899b4dc8dc51a191a11ea6c7 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/design/1207-delivery-records-start-counts.md | c0ce83633870d2660ed8b323d887b729250aaf0d |
| docs/architecture/design/1207-note-lines-name-issue.md | 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459 |
| docs/architecture/design/1207-earlier-names-from-reflog.md | 47be418cd9922edb196cf4bb10e4603137e7bc58 |
| docs/architecture/first-review-group-sign-off.md | c049e1c1a0f0289b446eacf0bd9ce1a7fa9441a5 |
| issue #1207 | fa91103721029d814b5b4ccbbd7ffd8c3d802610 |

## Policy

`docs/architecture/testing-policy.md` applies, and the change claims no
exemption. Each case marked `yes` is committed failing before its code. The change
edits a skill, so it also needs a walkthrough after `install-skills`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-004 | Only the next number opens, and opening it closes the one before | integration | planned | C1, C2 |
| O2 | FR-002 | The first round on a new issue opens delivery 1 | integration | planned | C3 |
| O3 | FR-003, issue #1207 | After 8 rounds with no delivery record, opening delivery 2 makes the next round 1 of 4 | integration | planned | C1 |
| O4 | FR-005, issue #1207 | A restart, a rebase, a rename, and a wfctl upgrade each keep the count | integration | planned | C4, C5, C6, C61 |
| O5 | FR-005, issue #1207 | A second branch at the cap gets no rounds, including after a merge | integration | planned | C7, C8 |
| O6 | FR-006, FR-008 | Adding 2 at 4 of 4 gives every group 4 of 6, the next start after 6 of 6 is refused, and no past run changes | integration | planned | C9 |
| O7 | FR-006 | Adding rounds to a closed or unopened delivery is refused | integration | planned | C10 |
| O8 | FR-007 | 0, a negative, a fraction, and a missing count are refused | unit | planned | C11 |
| O9 | FR-009 | A sign-off that covers every group, or a new delivery, ends the added rounds | integration | planned | C12, C46 |
| O10 | FR-010 | Without a prompt or a terminal, the command refuses and writes nothing, with auto-approve on or off | integration | planned | C13 |
| O11 | FR-011, E1 - E3 in delivery-rounds-follow-branch (E9 is accepted) | The guard refuses auto mode, every wrapped form, and the branch's own copy | unit | planned | C14 |
| O12 | FR-011, L1, L4 | The plain command with a quoted reason reaches the prompt, and a commit message naming it runs | unit | planned | C15 |
| O13 | FR-010 | Claude Code's `ask` rules and the Codex rules include the authorize command | unit | planned | C16 |
| O14 | FR-012, E7 | Each refusal condition writes nothing and gives its reason | integration | planned | C17 |
| O15 | FR-013, E5 | After either authorization, the guard and the `review` check still list the unreviewed commits | integration | planned | C18, C27 |
| O16 | FR-014 | The later of the delivery start and the sign-off starts the count | unit | planned | C19 |
| O17 | FR-015, T1 - T3, data-model.md § Delivery record | `review start`, both authorize commands, and the agent's sign-off each refuse a missing record, one that breaks any rule, and a lowered count, name the file, and say how to restore it. `wfctl status` shows the same error | integration | planned | C20 |
| O18 | FR-016, SC-004 | Start, status, the agent's sign-off, and the `review` check agree at every count with two deliveries | integration | planned | C21 |
| O19 | FR-017 | The cap message names the delivery, the limit, this branch's rounds, and both choices | integration | planned | C22 |
| O20 | FR-018, FR-022 | A round notes its issue, group, and delivery, and one with no delivery line counts as delivery 1 | unit | planned | C23, C24 |
| O21 | FR-019 | Two identical additions on one commit count twice, and a rebase keeps them | integration | planned | C25, C26 |
| O22 | FR-020, E6 | The check refuses the agent's sign-off at 4 of 6, and counts it at 6 of 6 and at 7 of 6 | unit | planned | C28 |
| O23 | FR-021 | Sorting every note changes neither the delivery nor the added rounds | unit | planned | C29 |
| O24 | FR-023, L2 | A sign-off covers commits and gives rounds as before, including on a release branch | integration | planned | C30, C31, C44 |
| O25 | FR-024 | The event holds the delivery, rounds, reason, counts, and how a person approved it | unit | planned | C32 |
| O26 | FR-025, SC-006 | The measurement lists each authorization once, with its delivery, added rounds, reason, time, and how a person approved it, and no other typed reason | unit | planned | C33 |
| O27 | FR-026 | The installed review skill, reference, and threat model describe the commands as they work | walkthrough | planned | C34 |
| O28 | spec.md, Edge Cases | Two starts at once, or a start during an opening, lose no round and count none twice | integration | planned | C35 |
| O29 | spec.md, Edge Cases | A failed note write or send keeps the local authorization. A failed send names `wfctl store reviews`, and a failed write says the next completed round or the agent's sign-off writes it, which it does | integration | planned | C36 |
| O30 | T4 | The guard refuses an authorization note written by hand | unit | planned | C37 |
| O31 | spec.md, Edge Cases | Two branches share added rounds, and a sign-off on one ends them only there | integration | planned | C38 |
| O32 | spec.md, Edge Cases | A delivery opened with rounds left starts at 0 of the cap, with none carried over | integration | planned | C39 |
| O33 | contracts/review-notes.md, Reading | A number repeated on several commits counts once, the larger of two conflicting lines applies, and a malformed line is ignored | unit | planned | C40 |
| O34 | FR-020, 1207-note-lines-name-issue | On a branch stacked on another issue's, the check uses only the lines of the issue the agent's sign-off names, and the lower issue's rounds don't count | unit | planned | C41 |
| O35 | data-model.md, Sign-off | A sign-off file with no authorization number reads as before every authorization | unit | planned | C42 |
| O36 | research.md R-005 | The hook loads the check for every refused authorize form, including one with quotes inside the word | unit | planned | C43 |
| O37 | 1207-delivery-records-start-counts, Verification | A delivery opened on a branch with more runs than the tally starts its next round | integration | planned | C45 |
| O38 | contracts/review-notes.md, Writing | A sign-off notes the authorization it follows, and a completed round and the agent's sign-off note each one that still applies. If one of the agent's writes fails, it writes none after it | integration | planned | C46, C47, C62 |
| O39 | FR-017, research.md R-008 | A first group at the cap is offered only its own sign-off | integration | planned | C48 |
| O40 | FR-010, contracts/cli.md § Approval | At a terminal, only the delivery number approves an authorization, and any other answer writes nothing | integration | planned | C49 |
| O41 | FR-027 | After the agent signs off, neither added rounds nor a new delivery lets it sign off again | integration | planned | C50 |
| O42 | plan.md § Risks | A first start that stops between the record and the round leaves the next start at round 1 of delivery 1 | integration | planned | C51 |
| O43 | plan.md § Constraints | The files an older wfctl reads keep the names and fields it expects | unit | planned | C52 |
| O44 | FR-027, research.md R-010 | Opening a delivery doesn't hide an earlier blocker from the agent's sign-off | integration | planned | C53 |
| O45 | FR-018, research.md R-009 | A run's note names the delivery it started in, whichever delivery is open when it's checked | integration | planned | C54, C55 |
| O46 | spec.md, Edge Cases, data-model.md | With `WFCTL_STATE_DIR` set, or no issue in the branch name, start and status count as they do today, ignore any delivery record, and write no line that names an issue | integration | planned | C56 |
| O47 | FR-009, FR-014 | A sign-off of only the first group keeps the added rounds, locally and on GitHub | integration | planned | C57 |
| O48 | contracts/review-notes.md, Reading | An agent sign-off that names no issue doesn't count when another line on the branch names one, and one that names two issues has to pass for both | unit | planned | C58 |
| O49 | FR-001, FR-019, research.md R-003 | Two authorizations at once each get their own number, and one whose delivery changed while it waited is refused | integration | planned | C59 |
| O50 | research.md R-003, data-model.md § Sign-off | Rounds added while a sign-off waits for its prompt still apply after it, locally and on GitHub, and the agent's sign-off reads the limit again before it writes | integration | planned | C60 |
| O51 | FR-023, data-model.md § Sign-off | With the delivery record missing or unreadable, a person's sign-off still covers the commits, warns, and writes no `sign-off follows` line | integration | planned | C63 |
| O52 | data-model.md § Round, § Run | A malformed `round.json` or `delivery.json` gives a clear result and no crash, and never hides a lost delivery record | integration | planned | C64 |
| O53 | contracts/review-notes.md, Writing | A person's sign-off writes its coverage line first, and running it again writes whichever line is missing | integration | planned | C65 |
| O54 | contracts/review-notes.md, Reading | An authorization on a commit the agent signed off stops GitHub from counting that sign-off until the groups review again or a person signs off | integration | planned | C66 |
| O55 | FR-028, E8, E10 | A branch at the cap that's renamed or copied to another issue's number, or to a name with no issue, stays at the cap in `review start` and `wfctl status` | integration | planned | C67, C68, C72 |
| O56 | FR-028, 1207-earlier-names-from-reflog, Decision | Each earlier run counts once through several renames, an amend, and a rename back, and only on the renamed branch | integration | planned | C69, C70 |
| O57 | FR-028, data-model.md § Sign-off | A person's sign-off for every group, or a delivery opened from the branch, ends the earlier rounds. A sign-off of only the first group, or a delivery opened from another branch, doesn't | integration | planned | C71 |
| O58 | FR-029, E11 | The agent's sign-off refuses after a rename until a person signs off, including a rename within one issue | integration | planned | C73 |
| O59 | L5, spec.md, Edge Cases | A rename before any review ran, a branch with no reflog, and a detached HEAD count as they do today | integration | planned | C74 |
| O60 | FR-017, contracts/cli.md | The cap message says how many rounds ran under which earlier name | integration | planned | C67 |
| O61 | delivery-rounds-follow-branch, Accepts (E12) | A new branch under another issue's number on the same commits uses that issue's count, as a stacked branch does | integration | planned | C75 |
| O62 | 1207-earlier-names-from-reflog, Decision, data-model.md § A group's standing | If git can't read the reflog, `review start`, the authorize commands, and the agent's sign-off refuse, status shows the error, and a person's sign-off still covers the commits | unit | planned | C76 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: follow #1079 through 8 rounds, a sign-off, a merge, and delivery 2 | O1, O3 | yes |
| C2 | new: opening the open delivery again, or skipping one, is refused | O1 | yes |
| C3 | new: a first review opens delivery 1 | O2 | yes |
| C4 | new: a new process at the cap is refused with a delivery record | O4 |  |
| C5 | new: a rebase at the cap is refused | O4 |  |
| C6 | tests/test_review_rename.py::test_a_rename_keeps_the_round_count. The message says 4 of the rounds ran on this branch | O4 |  |
| C7 | tests/test_review_rename.py::test_a_second_branch_on_the_same_issue_shares_the_count, changed to check the cap message too | O5 |  |
| C8 | new: a branch made after the merge keeps delivery 1's count | O5 |  |
| C9 | new: adding 2 rounds at the cap gives 4 of 6 and leaves the run folders byte-identical. Both added rounds run, and the next start is refused at 6 of 6 | O6 | yes |
| C10 | new: adding rounds to a closed or unopened delivery is refused | O7 | yes |
| C11 | new: each invalid count is refused | O8 | yes |
| C12 | new: a sign-off, and a new delivery, each end the added rounds in `review start` | O9 | yes |
| C13 | new: with no prompt and no terminal, authorize refuses with auto-approve on and off | O10 | yes |
| C14 | new: the sign-off's refused forms, run with both authorize commands, plus the plain form in auto mode, in every other mode that doesn't ask, in Bob Shell, and with the `ask` rule missing | O11 | yes |
| C15 | new: the plain command reaches the prompt, and a commit message naming it runs | O12 |  |
| C16 | new: the generated rules include the authorize command | O13 | yes |
| C17 | new: each of the refusal conditions writes nothing | O14 | yes |
| C18 | new: `gh pr create` is still refused after each authorization | O15 | yes |
| C19 | new: a decision table of sign-off before and after the delivery opened, with a row where the delivery starts at 8, the sign-off records 12, and the tally is 10, so 2 rounds are used | O16 | yes |
| C20 | new: delete the record, corrupt it, give it wrong types, break each rule in the data-model.md table (a gap in the numbers, a repeated authorization number, 0 rounds, negative rounds), and lower the tally, running each command O17 names every time, and check the restore step in each refusal | O17 | yes |
| C21 | new: compare the four checks at every count from 0 to 6 with two deliveries | O18 | yes |
| C22 | new: the cap message with rounds from two branches, and with rounds run before this change | O19 | yes |
| C23 | new: a completed round adds both note lines | O20 | yes |
| C24 | new: notes with no delivery line give today's recount in delivery 1, and with 4 of those rounds and delivery 2 open, the check refuses the agent's sign-off | O20 | yes |
| C25 | new: adding 2 rounds twice on one commit requires the cap plus 4 | O21 | yes |
| C26 | new: after a rebase, the check still requires the added rounds | O21 | yes |
| C27 | new: an authorization note on an unreviewed commit leaves it unreviewed | O15 |  |
| C28 | new: the recount at 4 of 6, 6 of 6, and 7 of 6 | O22 | yes |
| C29 | new: sort every note and recount | O23 | yes |
| C30 | tests/test_review.py::test_a_sign_off_at_the_cap_gives_the_group_three_more_rounds | O24 |  |
| C31 | tests/test_review_cli.py::test_sign_off_with_branch_signs_off_that_branch_and_leaves_main_checked_out | O24 |  |
| C32 | new: each authorization logs one full event, approved once at the prompt and once at a terminal | O25 | yes |
| C33 | new: measure one opening and one addition, check the delivery, rounds, reason, time, and approval of each, that each appears once, and that any other event's reason is dropped | O26 | yes |
| C34 | walkthrough: run `install-skills`, then follow the changed steps in `fanning-out-code-review` to the cap and through each choice, and the changed steps in `opening-a-change`. Run each authorize command as `docs/reference.md`, `README.md`, and `AGENTS.md` give it, and check T21 in `THREAT_MODEL.md` against what the commands do | O27 |  |
| C35 | new: concurrent starts, and a start while a delivery opens | O28 | yes |
| C36 | new: a failed note write, followed by a completed round that writes the line, and a failed send | O29 | yes |
| C37 | new: each hand-written authorization note form is refused | O30 |  |
| C38 | new: add rounds from one branch, use one on another, and sign off on the first | O31 | yes |
| C39 | new: open delivery 2 at 2 of 4, with 2 rounds added | O32 | yes |
| C40 | new: a table of repeated, conflicting, and malformed lines | O33 | yes |
| C41 | new: stack an issue on a branch whose sign-off follows authorization 3, add 2 rounds as authorization 1, and recount at 4 of 6. Also stack a delivery 1 branch on a delivery 2 branch. Last, with both issues in delivery 1 and no sign-off, put 3 completed rounds on the lower branch and 1 on the upper, and the check refuses at 1 of 4 | O34 | yes |
| C42 | new: read a sign-off file an older wfctl wrote | O35 | yes |
| C43 | new: run the refused forms through the hook, not the check alone, with `auth""orize` among them | O36 | yes |
| C44 | new: sign off a `release/v0.33.0` branch while an issue has two deliveries. It covers the commit, writes only today's note line, and changes no delivery | O24 | |
| C45 | new: remove the tally from a branch with 3 runs, open delivery 2, and start round 1 | O37 | yes |
| C46 | new: add rounds, sign off with the command, and recount from the notes it wrote. The added rounds no longer apply | O9, O38 | yes |
| C47 | new: read the notes after a completed round and after the agent's sign-off, each run with its command | O38 | yes |
| C48 | new: a first group at the cap gets only its own sign-off in the message | O39 | |
| C49 | new: run both authorize commands at a terminal with the right number, a wrong one, and an empty answer | O40 | yes |
| C50 | new: the agent signs off, the maintainer adds rounds or opens a delivery, the rounds are used, and the command and the recount both refuse a second agent sign-off | O41 | yes |
| C51 | new: stop a first start after the record is written and before the round, then start again | O42 | yes |
| C52 | new: after a start and a sign-off, the tally folders have digit-only names, `sign-off.json` keeps `sha`, `at`, and `rounds`, and `run.json` has the same fields as before | O43 | |
| C53 | new: a first group's run reports a blocker, delivery 2 opens, and the agent's sign-off is still refused. After the person signs off, that blocker no longer stops it | O44 | yes |
| C54 | new: open delivery 2 while a run is in progress, complete the run, and read its note | O45 | yes |
| C55 | new: run `review check` again on a delivery 1 run after delivery 2 opens, and on a run with no `delivery.json` | O45 | yes |
| C56 | new: put another issue's delivery record in a shared `WFCTL_STATE_DIR`, then start, complete a round, and read status and the note. Repeat on a branch with no issue | O46 | |
| C57 | new: add 2 rounds, sign off on the first group alone, and compare the limit in `review start` and in the recount | O47 | yes |
| C58 | new: recount an agent sign-off that names no issue, with and without another line that names one, and one that names two issues | O48 | yes |
| C59 | new: two additions at once, and a delivery that opens while another authorization waits for its confirmation | O49 | yes |
| C60 | new: add rounds during a person's sign-off prompt, then recount from the notes the sign-off wrote and compare that limit with the local one. Also add rounds between the agent's checks and its write | O50 | yes |
| C61 | new: start from the tally folders an older wfctl wrote, with no `round.json` and no `deliveries.json`. At 4 of 4 the start is refused, and at 3 of 4 it's round 4 | O4 | |
| C62 | new: fail each note write of the agent's sign-off in turn, and check that no later line is written | O38 | yes |
| C63 | new: sign off with the record missing after a round named a delivery, and with it unreadable. The commits are covered, and the notes hold no `sign-off follows` line | O51 | yes |
| C64 | new: give `round.json` and `delivery.json` each an empty file, broken JSON, and a wrong type, then run `review start`, `review check`, and status. With `deliveries.json` gone too, a malformed `round.json` still refuses the start | O52 | yes |
| C65 | new: fail each note write of a person's sign-off in turn, then run it again and compare the local limit with the recount | O53 | yes |
| C66 | new: the agent signs off, then the maintainer adds rounds or opens a delivery on that commit. The check stops counting the sign-off, and counts the commit after a person signs off | O54 | yes |
| C67 | new: use 4 of 4 rounds, rename the branch to another issue's number, and start. It's refused at 4 of 4, the message gives the earlier name, and status agrees. Repeat at 2 of 4, where the next start is round 3. The message also says all 4 rounds ran on this branch | O55, O60 | yes |
| C68 | new: the same at the cap with `git branch -c`, and with a rename in a linked worktree | O55 | yes |
| C69 | new: rename twice to two issues, run one round under each, amend, then rename back to the first issue, and check the count at each step | O56 | yes |
| C70 | new: rename into an issue that already used 3 rounds. The renamed branch counts both, and the issue's other branch still counts 3 | O56 | yes |
| C71 | new: after a rename at the cap, a decision table of a full sign-off, a first-group sign-off, a delivery opened here, and one opened from another branch. Also read a `sign-off.json` with no `earlier` field and a malformed one. Then open delivery 3 from another branch, and the renamed branch is at 0 of 4. Also copy one branch twice and open a delivery from one copy, and the other copy keeps its 4 rounds | O57 | yes |
| C72 | new: in the main checkout, rename a branch at the cap to a name with no issue. Then rename to another issue with `WFCTL_STATE_DIR` set, where the shared folder isn't counted twice. Also use 4 of 4 as `scratch`, rename it to `983-new-name`, and the next start is refused | O55 | yes |
| C73 | new: under auto-approve, rename a branch whose last run reported a blocker, to the same issue and to another. The agent's sign-off is refused each time, and status asks for the user. After a person signs off, the rename no longer stops it. Also open delivery 2 from the renamed branch and use its rounds, and sign off on only the first group. The agent is still refused after each | O58 | yes |
| C74 | new: rename before any run, and start on a branch with `core.logAllRefUpdates` off. Also start on a detached HEAD in the main checkout | O59 | |
| C75 | tests/test_review_rename.py::test_another_issue_starts_its_own_count | O61 | |
| C76 | new: make the reflog read fail, then run `review start` and status, `wfctl review agent-sign-off`, and `wfctl review authorize delivery`, which refuse and write nothing. A person's sign-off covers the commits and warns | O62 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C14, C15, C37 |
| P2 silence reads as success | C20: a missing record refuses. C76: a failed reflog read refuses. An empty reflog is accepted in the threat model (T7). C62, C65: a failed note write isn't skipped over |
| P3 presence stands in for the condition | C20: a record that exists with wrong contents refuses. C58: a sign-off that names no issue isn't read as having no added rounds |
| P4 two components disagree | C21 |
| P5 gate trusts an input the actor can change | C28: GitHub recounts from the notes. An edited record that still reads correctly is accepted in the threat model (T5) |
| P6 fallback inherits another's state | C17: no issue in the branch name, or a shared state folder, refuses. C56: neither one reads another issue's record. C41: a stacked branch doesn't use the lower issue's lines. C70: an issue's other branches aren't charged for a renamed branch's rounds |
| P7 shipped step can't be invoked | C15, C34 |
| P8 second host behaves like the first | C13, C16: a host that can't ask is refused |
| P9 install leaves state behind | C16 for the new rule, and C1 and C24 for issues reviewed before the change |
| P10 hand-edited value crashes | C20, C64, C71 |
| P11 instructions contradict the code | C34 |

## Escalations

None.

## Assumptions

- C6's test also asserts the cap message, which this change rewords. Its expected text
  changes with C22, and its refusal doesn't. C7's test gains the same message check.
- Git keeps the wording of its renamed and copied reflog entries. C67 and C68 use real
  branches, so they fail if it changes.
- Claude Code asks for the plain command once the `ask` rule is installed. The
  spec's validation checks it by hand, since a test can't see the prompt.

## Completion criteria

- Every case passes in `uv run wfctl verify`.
- `uv run wfctl doctor` reports nothing that still stands.
- The PR gives the figures from `wfctl measure`.
- The C34 walkthrough is recorded under `Implementation`.
- The PR says that Claude Code's prompt for the authorize command hasn't been tried,
  since that needs the shared tool reinstalled. The maintainer tries it afterward.

## Assessment

Verdict: gaps

- TR-021 (MAJOR) No case shows that opening a delivery leaves the agent's sign-off refused after a rename.
- TR-022 (MAJOR) No case renames a branch that ran its rounds under a name with no issue.
- TR-023 (MAJOR) C76 doesn't run the agent's sign-off when the reflog read fails.
- TR-024 (MAJOR) No case opens a later delivery from another branch after a renamed branch opened its own.
- TR-025 (MAJOR) No case checks the cap message's count for this branch after a rename.

Reviewed: test-plan.md (planned part) 0ae44017952a5f7b6eaf2545c011c7ecfa8fbd85 on 2026-12-15T13:36Z

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.

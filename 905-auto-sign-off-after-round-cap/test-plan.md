# Test plan: Auto-approve signs off once the round cap ends the review

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 05fd772fd208f04efc324e481b0837080b74a7f7 |
| spec.md | 7cdfd23c54617bdf867f6a33c331a5dd6a8c1a16 |
| plan.md | c3e1f7e6e3432ec1cb6923cfd5fc9e5dcb67ba8a |
| research.md | 83c959e0b6d5e9be246909d54b0b7d2b3d3aa6ed |
| data-model.md | cc08b66874ed87497c0a6b2afebb409532c66912 |
| quickstart.md | 2694ae68902cc62f34bcc0e18e7db5b7b0446727 |
| contracts/cli.md | 93c362f309454951384115ea314a6c0689830a1d |
| docs/architecture/agent-signs-off-at-round-cap.md | 592bc78812d148cd1c3fcdf1ef0b51e91880fca8 |
| docs/architecture/design/905-agent-sign-off-own-file.md | 79a4fe4ba1924428186755eca38813f020aed72d |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| issue #905 | 5d00951483b48569d97a4a6cc2605113faf6810c |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so each behavior gets a failing test committed before the code that makes it pass. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #905 proposal 1; record Consequences | With no `review.rounds` on the trunk, the cap is 4 | unit | planned | C1 |
| O2 | record E1, E2; FR-005, FR-016 | `review agent-sign-off` refuses with auto-approve off, and with the mode on but no grant event, writes nothing, and names the person's sign-off | integration | planned | C2 |
| O3 | record E4 | It refuses when the trunk's cap is 0 | integration | planned | C3 |
| O4 | record E3; failed-check list item 3 | It refuses while an owing group has rounds left, and says to run that group's next round | integration | planned | C4 |
| O5 | record E5, I1; FR-003, FR-004 | It refuses on a `BLOCKER` line in the last completed round of any required group, owing or not, fixed or not, and on any `Severity:` line in the last round of the `security` group whatever its skill, or of any group running `reviewing-security` | integration | planned | C5, C5b, C6, C6b |
| O6 | record E6, E8 | A second agent sign-off is refused until a person signs off, and an agent sign-off gives no group more rounds | integration | planned | C7, C8 |
| O7 | record E7 | A cap set only on the branch's `wfctl.json` is ignored | integration | planned | C9 |
| O8 | record E10 | It refuses while the first group hasn't reviewed the branch, and says to run it | integration | planned | C10 |
| O9 | record E11 | It refuses a `--head` that isn't the branch's tip | integration | planned | C11 |
| O10 | record L2, decision; FR-010 | With every owing group at the cap and no blocker, it signs off, writes `reviews/agent-sign-off.json`, adds `signed off by auto-approve` to the head's note, and sends the notes to `origin` | integration | planned | C12 |
| O11 | level-3 record | The guard and `wfctl status` count the commits under an agent sign-off as reviewed, alongside a person's sign-off | unit | planned | C13 |
| O12 | record E9; FR-011 | `check reviews` counts the agent's line only when every owing group has `reviewed by` notes on at least the cap's number of branch commits since the latest sign-off note | integration | planned | C14, C15 |
| O13 | record E10 | `check reviews` doesn't let the agent's line stand in for a first group with no review on the branch | integration | planned | C16 |
| O14 | record S1 | `check reviews` prints the agent's sign-off as auto-approve's, never a person's | integration | planned | C14 |
| O15 | record R1; spec Clarifications | `check-body` reports a PR body that doesn't name the agent's sign-off by its short sha, when the branch has one, and says nothing when it has none | unit | planned | C17 |
| O16 | record L1; FR-017 | A person's sign-off after the agent's gives every group the cap's rounds again, and a person can sign off on the agent's own commit and get `signed off by a person` there | integration | planned | C8, C25 |
| O17 | record L4; `prompt-approves-person-commands` | The worktree guard lets `wfctl review agent-sign-off --head <sha>` through in auto mode, and still refuses `wfctl review sign-off` there | unit | planned | C18 |
| O18 | record Consequences; issue proposal 3; FR-015 | The review skill and `opening-a-change` tell the agent, under auto-approve at the cap, to file each unfixed verified finding with the issue template, link it in the table, and then run the agent sign-off, and to stop on a blocker or a security finding | walkthrough | planned | C19, C20 |
| O19 | record E12 | An older wfctl reads `signed off by auto-approve` as no sign-off | unit | reused | C21 |
| O20 | record T1 | A hand-written notes append is refused by the guard | unit | reused | C22 |
| O21 | spec edge cases | A malformed `reviews/agent-sign-off.json` reads as no agent sign-off, so its commits stay unreviewed | unit | planned | C23 |
| O22 | spec Clarifications; FR-003 | It refuses while an owing group's latest round never completed, and says the run stops for the user | integration | planned | C24 |
| O23 | research R2 | The recount reads the cap from the `--base` trunk in a detached checkout, the same ref `required_at` reads the groups from | integration | planned | C14 |
| O24 | FR-018 | A rerun on the same tip after a failed note write writes the missing note rather than refusing | integration | planned | C26 |
| O25 | FR-019 | It refuses in a repository missing the `ask` rule for `wfctl auto-approve on` | integration | planned | C27 |
| O26 | FR-020 | It refuses, writing nothing, when the local notes recount wouldn't count the sign-off, such as rounds tallied on another branch of the issue | integration | planned | C28 |
| O27 | FR-021 | Under auto-approve with a grant, `review start`'s cap refusal names the agent's path, and without auto-approve it asks the user as before | integration | planned | C29 |
| O28 | contract row 5 | With nothing owed at the tip, it prints `nothing unreviewed; no sign-off needed` and exits 0 | integration | planned | C30 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_review_config.py::test_the_default_cap_is_three_rounds, renamed and changed to 4 | O1 | yes |
| C2 | new: agent sign-off refuses with the mode off, and with `mode.json` on and no grant event; no `agent-sign-off.json` and no note afterwards; the refusal and `--help` name `wfctl review sign-off` | O2 | yes |
| C3 | new: agent sign-off refuses when the trunk sets `review.rounds` to 0 | O3 | yes |
| C4 | new: agent sign-off refuses while code owes a commit and has run 2 of 4 rounds | O4 | yes |
| C5 | new: agent sign-off refuses on a `**BLOCKER**` line in the last code report while code owes commits | O5 | yes |
| C5b | new: agent sign-off refuses on a `Severity: Medium` line in security's last report when security reviewed the tip and owes nothing | O5 | yes |
| C6 | new: agent sign-off refuses on a `* Severity: Medium` line in the last security report; a report with prose mentioning "a blocker" doesn't refuse | O5 | yes |
| C6b | new: agent sign-off refuses on a `Severity:` line from a `security` group whose skill is `code-review` | O5 | yes |
| C7 | new: a second agent sign-off after a new commit is refused | O6 | yes |
| C8 | new: `review start` still refuses at the cap after an agent sign-off, and runs again after a person's sign-off | O6, O16 | yes |
| C9 | new: a branch `wfctl.json` with `rounds: 1` doesn't let the agent sign off after one round | O7 | yes |
| C10 | new: agent sign-off refuses while the first group hasn't reviewed | O8 | yes |
| C11 | new: agent sign-off refuses a `--head` other than the tip | O9 | yes |
| C12 | new: agent sign-off at the cap with no blocker writes the state file and the note line, and `origin` has the notes ref afterwards | O10 | yes |
| C13 | new: `coverage_from_state` returns the agent's commit beside the person's, and `pending_at_head` reads nothing owed under it | O11 | yes |
| C14 | new: `check reviews --base main` in a detached checkout passes on an agent note with every owing group noted on the cap's number of commits, and prints the auto-approve line | O12, O14, O23 | yes |
| C15 | new: C14's fixture with code's notes removed from two commits; `check reviews` fails and lists code | O12 | yes: fails before only in that C14's fixture passes nothing today, so C15 is asserted together with C14 in one test, and the test fails before the change on its C14 half |
| C16 | new: C14's fixture with the trunk marking a first group never noted; `check reviews` fails and lists it | O13 | yes, with the same pairing as C15 |
| C17 | new: `check-body` reports a body missing the agent sign-off's short sha when `reviews/agent-sign-off.json` names a branch commit, and nothing with no such file | O15 | yes |
| C18 | new: guard in auto mode lets `wfctl review agent-sign-off --head <sha>` through and refuses `wfctl review sign-off --head <sha>` | O17 | |
| C19 | new: skill text test that the review skill names `wfctl review agent-sign-off`, filing before it, and the stop on a blocker or security finding | O18 | yes |
| C20 | walkthrough: install the skills and follow the at-cap path under auto-approve on a scratch branch | O18 | |
| C21 | inspection: the released `coverage_from_notes` matches sign-off lines by equality with `signed off by a person`, so `signed off by auto-approve` falls to the `reviewed by ` prefix test and is skipped | O19 | |
| C22 | tests/test_worktree_guard.py, the existing refusal of `git notes ... append` | O20 | |
| C23 | new: a malformed agent sign-off file leaves `coverage_from_state` with no agent tip | O21 | |
| C24 | new: agent sign-off refuses when code's fourth run has no completed reports | O22 | yes |
| C25 | new: after an agent sign-off at H, `review sign-off --head H` lists the commits and writes `signed off by a person` on H | O16 | yes |
| C26 | new: after an agent sign-off whose note was deleted, a rerun with the same `--head` writes the note and exits 0 | O24 | yes |
| C27 | new: agent sign-off refuses when `.claude/settings.json` lacks the `auto-approve on` ask rule | O25 | yes |
| C28 | new: agent sign-off refuses when code's rounds were tallied on another branch of the issue and its notes show fewer than the cap; nothing written | O26 | yes |
| C29 | new: `review start` at the cap prints the agent path under auto-approve with a grant, and the ask-the-user line without | O27 | yes |
| C30 | new: agent sign-off with nothing owed exits 0 with the nothing-unreviewed line | O28 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C6, C6b: decorated `**BLOCKER**` and `* Severity:`, and prose mentioning "a blocker" that must not match |
| P2 silence reads as success | C2, C15: a missing mode file and a missing note read as refusal, never as a sign-off |
| P3 presence stands in for the condition | C15: an agent note line present without the counted rounds fails |
| P4 two components compute the same fact and disagree | C13, C14, C28: the guard, `check reviews`, and the local recount agree on the same branch |
| P5 a gate trusts an input the gated actor can change | C9, C15, C27: the branch's cap is ignored, CI recounts from the notes, and a repo without the ask rule is refused |
| P6 a fallback inherits another thing's state | C8, C25: the agent sign-off doesn't inherit the person's window, and doesn't stand in for the person's note |
| P7 a shipped step can't be invoked by the agent told to run it | C18, C20, C29 |
| P8 second host behaves like the first | no: the command runs the same under every host, and only the guard's auto-mode rule differs, which C18 covers |
| P9 install leaves state behind | no: the change adds no installed file beyond skill text, which install already replaces |
| P10 hand-edited value crashes | C23: a malformed `agent-sign-off.json` reads as no agent sign-off; C2 covers a `mode.json` with no grant event behind it |
| P11 skill instructions contradict the code | C19, C20, C29 |

## Escalations

None. The level-2 record states every outcome the obligations test, including what each failed check leads to.

## Assumptions

- Each completed round notes a distinct head commit, since fix commits move the head between rounds. A round on an unchanged head leaves one note, and the local recount (C28) refuses it before CI would.
- The shipped rubrics keep `BLOCKER` and `Severity:` as their markers. A summary line such as `BLOCKER: none` also matches, which stops the run and fails safe.

## Completion criteria

Every `planned` case passes, every `Fails before` case was seen failing before its code, and the walkthrough in C20 follows the skill text to a sign-off on a scratch branch.

## Assessment

Verdict: gaps

- PR-008: FR-016's `--help` half has no case; O2/C2 assert only that the refusal names `wfctl review sign-off`.
- PR-010: the recount's group set depends on the caller, and `unlisted` passes one group; no case runs `unlisted` on a branch with an agent line CI wouldn't count.

Reviewed: plan.md c3e1f7e6e3432ec1cb6923cfd5fc9e5dcb67ba8a on 2026-12-04T23:13Z

## Open clarifications

None.

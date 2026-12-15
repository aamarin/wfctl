# Test plan: Each branch keeps its own state in a shared folder

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | dfad7fbc1d9e0a6ff5af85106d169846e17e23e2 |
| design.md | 928a97f41aa46c415e8fd4256f4336336ecebcd9 |
| plan.md | 6851271371ec522bf1d8bd1815c9489066f51435 |
| research.md | dd55bb6df32b12ea36309dc3d3966c418d98caf7 |
| data-model.md | f5a1db7ca1a551636add1d12a447136e1f577215 |
| quickstart.md | c41cb65e5718c072666787c542bd687483808ec0 |
| contracts/functions.md | 2896e72b4225411c0e234447354f19bd5a8a73b3 |
| contracts/cli-output.md | 123b4e59ec1e224bf88488af3521e2d0500518cd |
| issue #1212 | 9dcc763571048dd47a905cd166f8ffce7b2987ca |
| docs/architecture/state-folder-per-branch.md | b367f21f87f891340d9276ed1f19d0a64254164f |
| docs/architecture/design/1212-override-in-project-lookup.md | 07e9249b8e890be393890bbfe7613687d473cb87 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/approvals-carry-branch-id.md | 5443123e337d500db8e52a126cb49b3263c2bf48 |
| docs/architecture/approval-mode-is-stored-intent.md | 783f17d504f148787e8acde29d7054971a57350d |
| docs/architecture/design/1212-approval-readers-take-branch-id.md | 51170f798af21a0de561fc3bc76c13abcdb14410 |

## Policy

`docs/architecture/testing-policy.md` applies. Each case marked `yes` under
`Fails before` is committed failing before the code that makes it pass. This
change claims no exemption.

## Obligations

In the Source column, "record" is `docs/architecture/state-folder-per-branch.md`
and "level 3" is `docs/architecture/design/1212-override-in-project-lookup.md`.
"ID record" is `docs/architecture/approvals-carry-branch-id.md`.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-002; record E1 | Auto-approve turned on for one branch reads as off on another | integration | planned | C1 |
| O2 | FR-002; record E2 | A sign-off on one branch covers no commit on another | integration | planned | C2 |
| O3 | FR-002; record S1 | A passing verify on one branch doesn't count on another | integration | planned | C3 |
| O4 | FR-004; record T1, issue #1212 | A stop on one branch never clears another branch's pane, and a stop or a start on one never brings back another's ownership notice, the two #1132 scans | integration | planned | C4, C5 |
| O5 | FR-013; record E3 | A branch renamed at the cap stays at the cap, with the variable set and unset | integration | planned | C6, C7 |
| O6 | FR-014; record E4 | A worktree branch renamed to name no issue is refused with the variable set | integration | planned | C8 |
| O7 | FR-017; record E5 | Old rounds at the top of the folder set the lowest count for every issue, and the cap message gives their path | integration | planned | C9, C10 |
| O8 | FR-016; record E6 | An old approval, sign-off, or verify result at the top of the folder counts for no branch | integration | planned | C11 |
| O9 | FR-019; record E7 | Auto-approve's sign-off refuses when only old rounds reached the cap | integration | planned | C12 |
| O10 | FR-013; record L1 | Two branches on one issue share its round count | integration | planned | C13 |
| O11 | FR-003; record L2, issue #1212 | A branch's first review in a folder with no old rounds is round 1 of 4, and its reviewers get only that branch's history | integration | planned | C14 |
| O12 | FR-005; record L3 | `wfctl state-dir --branch` prints another branch's folder while the variable is set | integration | planned | C15 |
| O13 | FR-018; record, Decision | Old state is unchanged after every command that reads it | integration | planned | C16 |
| O14 | FR-020; record, Consequences | `wfctl start` and `wfctl doctor` name the old state, and the line doesn't make `doctor` fail | integration | planned | C17, C18 |
| O15 | FR-021; record, Consequences | A branch's new run numbers continue after the old ones | integration | planned | C19 |
| O16 | FR-022; record, Consequences; issue #1212 | `wfctl measure` marks a measurement as uncertain when it holds an event or a run it can't tie to the branch | integration | planned | C20, C21 |
| O17 | FR-024; issue #1212 | The default layout behaves as it did | integration | reused | C22 |
| O18 | FR-005; record, Consequences | The PR guard answers for another branch while the variable is set | integration | planned | C23 |
| O19 | FR-023; record, Consequences | Old events that name the branch are still measured | integration | planned | C24 |
| O20 | FR-001; level 3 | Each lookup returns the branch, issue, or project folder under the folder the variable names | unit | planned | C25 |
| O21 | FR-015; level 3 | `wfctl review start` and `wfctl status` report the same round count with old rounds present | integration | planned | C26 |
| O22 | SC-001; issue #1212 | Two real worktrees sharing one folder stay separate for approval, sign-off, review history, verify, session restart, and measurement | walkthrough | planned | C27 |
| O23 | FR-002, FR-013; issue #1212 | With the variable set, a rename, a restart, a rebase, or an upgrade never restores a used round and never gives one branch another's approval. | integration | planned | C6, C9, C11, C28, C29, C30 |
| O24 | FR-006; ID record E1, E2; issue #1212 | A branch that takes a deleted branch's name has auto-approve off | integration | planned | C31, C32 |
| O25 | FR-006, FR-010; ID record E3; issue #1212 | An old sign-off opens no extra rounds for a branch that reuses the name, and still covers its own commits | integration | planned | C32, C33, C34 |
| O26 | FR-007; ID record E4 | An approval with no ID doesn't count, and turning auto-approve on again replaces it | integration | planned | C34, C54 |
| O27 | FR-009; ID record E5 | The agent's sign-off refuses on a deleted branch's grant | integration | planned | C35 |
| O28 | FR-006; ID record E6 | Two repositories with the same folder and branch names don't share auto-approve | integration | planned | C36 |
| O29 | FR-008; ID record L1 to L3; issue #1212 | A rebase, a restart, and adding the worktree again each keep auto-approve and the extra rounds | integration | planned | C37 |
| O30 | FR-008; ID record L4 | Auto-approve turned on by the creation hook counts for the new branch | integration | planned | C38 |
| O31 | FR-010, FR-011; ID record L5, Consequences | If the ID can't be saved, `auto-approve on` fails with the reason. A sign-off covers its commits, opens no rounds, and says so | integration | planned | C39, C40, C53 |
| O32 | FR-012; ID record, Consequences | `wfctl auto-approve` and `wfctl status` say when a saved approval doesn't count | integration | planned | C41, C58, C60 |
| O33 | FR-002 | A handoff saved on one branch isn't shown on another | integration | planned | C42 |
| O34 | FR-025 | The release note and the docs say what to redo after upgrading | walkthrough | planned | C43 |
| O35 | FR-002; research R10 | No skill tells the agent that branches share a handoff when the variable is set | walkthrough | planned | C45 |
| O36 | FR-011; research R2, R3 | Approvals saved at the same moment, on one branch or several, all count | integration | planned | C46, C47 |
| O37 | research R1; level 3 (approval readers) | If the ID lookup runs out of time, the Stop hook lets the stop through and says so | integration | planned | C48 |
| O38 | research R1 | The Stop hook's median time rises by 20 ms or less | walkthrough | planned | C49 |
| O39 | FR-006; research R4 | No ID is saved for a branch that doesn't exist locally, so a later branch with that name gets no approval | integration | planned | C50 |
| O40 | record, Consequences; research R5 | If old rounds put a group at the cap, the user's sign-off opens the cap's number of rounds again | integration | planned | C51 |
| O41 | FR-019; research R6 | After the user signs off past old rounds, the agent can sign off once the branch's own rounds reach the cap | integration | planned | C52 |
| O42 | contracts/cli-output.md; research R12 | `wfctl timings` reads each branch's folder and adds the old log's events, and an old event that names no branch counts only toward the verify figures | integration | planned | C55 |
| O43 | FR-018; research R11 | The worktree guard allows a write to any branch's folder under the shared folder, and refuses one to the old state when that's inside another checkout | integration | planned | C56 |
| O44 | FR-013; issue #1212 Scope; research R13 | In a shared folder, a branch at the cap stays at the cap when it's renamed to another issue's number, or to a name with no issue in the `main` checkout | integration | planned | C57 |

## Cases

"Shared folder" means `WFCTL_STATE_DIR` is set to one folder for two worktrees,
on `11-aaa` and `22-bbb`.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: auto-approve on for `11-aaa` in a shared folder reads as off on `22-bbb` | O1 | yes |
| C2 | new: with `22-bbb` created from the commit signed off on `11-aaa`, that commit still needs a review on `22-bbb`, and the sign-off opens no rounds there at the cap | O2 | yes |
| C3 | new: a verify pass on `11-aaa` leaves `22-bbb` needing one, with both branches at the same commit | O3 | yes |
| C4 | new: a stop on `22-bbb` doesn't satisfy the first #1132 scan for `11-aaa` | O4 | yes |
| C5 | new: a stop, and separately a start, on `22-bbb` doesn't bring back the ownership notice on `11-aaa` | O4 | yes |
| C6 | new: 4 rounds on `11-aaa`, renamed to `11-bbb` in a shared folder, still refuses round 5 | O5, O23 | |
| C7 | tests/test_review_rename.py::test_a_rename_keeps_the_round_count | O5 | |
| C8 | new: `11-aaa` renamed to `scratch` in a shared folder is refused | O6 | yes |
| C9 | new: old rounds of 0, 3, 4, and 5 give those counts on an issue with no tally, and the cap refuses from 4. Runs with the rounds only in `rounds/code`, only in `reviews/code/runs`, and in both with different counts, where the larger one applies | O7, O23 | |
| C10 | new: the refusal at the cap says the old rounds name no branch and gives the path of the folder with the larger count, for each of the three layouts in C9 | O7 | yes |
| C11 | new: an old `mode.json`, sign-off, and verify result at the top of the folder each leave both branches without it, with both branches on the signed-off and verified commit. Runs on an old folder whose events all name `11-aaa`, and on one whose events name both branches | O8, O23 | yes |
| C12 | new: `agent-sign-off` on a branch with no runs refuses when 4 old rounds reached the cap, with the old-rounds message in `contracts/cli-output.md`, and `wfctl status` doesn't offer the agent's sign-off | O9 | yes |
| C13 | new: in a shared folder, a review on `11-aaa`, then one on `11-bbb`, is round 2 of 4. `tests/test_review_rename.py::test_a_second_branch_on_the_same_issue_shares_the_count` covers the default setup | O10 | |
| C14 | new: the first review on `22-bbb` after one on `11-aaa` is round 1 of 4, with no earlier run in its brief | O11 | yes |
| C15 | new: `state-dir --branch 22-bbb` from `11-aaa` prints the folder that `22-bbb` itself uses | O12 | yes |
| C16 | new: the files at the top of the folder have the same names and bytes after start, status, doctor, review start, review check, both sign-offs, `auto-approve on` and `off`, verify, measure, timings, end, and the worktree removal hook. Runs on both old folders in C11 | O13 | yes |
| C17 | new: start and doctor print both lines in `contracts/cli-output.md`, including that the old state grants nothing, and doctor exits 0. Runs once for each name in research R7 | O14 | yes |
| C18 | new: a shared folder holding only a `.git` folder and a project folder prints no such line | O14 | |
| C19 | new: with old run `code/1` present, the branch's first run is `code/2` | O15 | |
| C20 | new: a measurement holding an event that names no branch is marked as uncertain | O16 | yes |
| C21 | new: a measurement holding an old review run is marked as uncertain, and one from the branch's own folder isn't | O16 | yes |
| C22 | the default-layout tests: `tests/test_paths.py`, `tests/test_timings.py`, `tests/test_review_rename.py`, `tests/test_review_gate.py`, `tests/test_worktree_guard.py`, `tests/test_worktree_handoff.py`, `tests/test_worktree_remove.py`, `tests/test_agent_session.py`, `tests/test_restart_hook_cli.py`, and `tests/test_state_store.py`, leaving out each test that sets `WFCTL_STATE_DIR`. They change only in the calls that now take a branch ID and the approvals they set up | O17 | |
| C23 | tests/test_review_gate.py::test_a_state_dir_override_refuses_judging_another_branch, changed for O18: `gh pr create` and `gh pr merge` for another branch are judged on that branch's own reviews | O18 | yes |
| C24 | new: old events naming `11-aaa` are in its measurement and not in `22-bbb`'s | O19 | |
| C25 | new: the branch, round, and project lookups with the variable set, unset, and empty, and with a branch name containing `/` | O20 | yes |
| C26 | new: `review start` and `status` both give the largest of the tally, the branch's runs, and the old rounds. Runs three times, with each source the largest once | O21 | |
| C27 | walkthrough: two real worktrees on an isolated folder, following the live check in #1212 | O22 | |
| C28 | new: `11-aaa` renamed to `11-ccc` in a shared folder gets neither auto-approve nor the sign-off from `22-bbb`, with the signed-off commit on both branches | O23 | yes |
| C29 | new: after 4 rounds on `11-aaa`, a session restart still refuses round 5, and auto-approve on `22-bbb` stays off for `11-aaa` | O23 | yes |
| C30 | new: after 4 rounds on `11-aaa`, a rebase onto the commit signed off on `22-bbb` still refuses round 5. That commit still needs a review on `11-aaa`, and auto-approve stays off | O23 | yes |
| C31 | new: auto-approve on for `11-aaa`, then the branch is deleted and created again, reads as off, with the variable set and unset | O24 | yes |
| C32 | new: `22-bbb`, with its own approval and so its own ID, is renamed to the deleted `11-aaa`. Auto-approve reads as off, and the sign-off from the deleted branch opens no rounds | O24, O25 | yes |
| C33 | new: 4 rounds and a sign-off on `11-aaa`, then a new `11-aaa`, refuses round 5, and the commit signed off in the branch's own folder stays covered. Runs with the variable set and unset | O25 | yes |
| C34 | new: a `mode.json` with no ID leaves auto-approve off, and `auto-approve on` then turns it on. A `sign-off.json` with no ID opens no extra rounds and still covers its commits. Runs on a branch with an ID and on one without | O25, O26 | yes |
| C35 | new: `agent-sign-off` on the new `11-aaa` refuses because auto-approve is off, with the old grant in the event log. The new branch has enough completed and noted rounds that no other check refuses it | O27 | yes |
| C36 | new: with `app` in two parent folders, both on `11-aaa` with one state root, auto-approve turned on in one reads as off in the other | O28 | yes |
| C37 | new: auto-approve and the extra rounds still count after a rebase, after `wfctl start`, and after the worktree is removed and added again | O29 | |
| C38 | new: `auto-approve on` before any session on a new branch reads as on afterward | O30 | |
| C39 | new: with git's settings locked or read-only, `auto-approve on` exits 1 with the reason and leaves the mode off | O31 | yes |
| C40 | new: a release branch's sign-off covers its commits when no ID can be saved | O31 | |
| C41 | new: an approval whose ID differs, and one with no ID, each print their reason: auto-approve in `wfctl auto-approve` and `wfctl status`, and the sign-off in `wfctl status` | O32 | yes |
| C42 | new: `status --session` on `22-bbb` doesn't print the handoff saved on `11-aaa` in a shared folder | O33 | yes |
| C43 | walkthrough: check that the release note and `docs/reference.md` each carry every FR-025 instruction, and that no text in `docs/reference.md` still says branches share one log or folder. Then follow the instructions in the default setup and in a shared folder | O34 | |
| C45 | walkthrough: check that no shipped skill or command file still says branches share a handoff. Install the skills, then follow the changed step in each file: end a session on one of two branches sharing a folder, reject a plan review BLOCKER through `plan-review`, and leave a finding open through `resolving-engineering-findings`. Each handoff holds only its own branch's entries | O35 | |
| C46 | new: 20 branches turn auto-approve on at once, and it reads as on for each | O36 | |
| C47 | new: the first command pauses between reading the ID and saving it, a second approval on the same branch starts, and both end up with the same ID | O36 | yes |
| C48 | new: when only the `git config` lookup for the ID hangs, the hook lets the stop through within its limit and prints the message | O37 | yes |
| C49 | walkthrough: time the Stop hook 20 times before the change and 20 times after it | O38 | |
| C50 | new: `auto-approve on` exits 1 for a branch that doesn't exist locally and on a detached `HEAD`, and writes no setting. A sign-off on a detached `HEAD` covers its commits and opens no rounds | O39 | yes |
| C51 | new: with 4 old code rounds and none on the branch, a sign-off lets `review start code` run as round 1 of 4 | O40 | |
| C52 | new: with 4 old rounds, a sign-off, and 4 completed rounds on the branch, `agent-sign-off` isn't refused for old rounds | O41 | |
| C53 | new: at the cap, with an ID that can't be saved, `review sign-off` exits 0, names the commit it covers, prints the `⚠` line with git's reason, and doesn't say more rounds are open. The commit then reads as reviewed, `sign-off.json` has no `branch_id`, the count stays at 4 of 4, and the next commit's `review start` is refused. If `sign-off.json` can't be written, the command exits 1 and covers nothing. Runs with the variable set and unset | O31 | yes |
| C54 | new: a `branch_id` of `null`, a number, or an empty string in the branch's own `mode.json` and `sign-off.json`, an empty `wfctl-id` in git's settings, and a `mode.json` that isn't valid JSON each count as no approval, and no command crashes | O26 | yes |
| C55 | tests/test_timings.py::test_a_pinned_log_counts_each_branchs_span_and_verify_under_that_branch, changed for O42: branch folders and an old log together give each branch its events once, and an unnamed old verify counts only toward the verify figures. The heading about one folder for every branch is gone | O42 | yes |
| C56 | tests/test_worktree_guard.py::test_the_hook_honours_the_state_dir_override, changed for O43: with the shared folder inside the `main` checkout, a write to another branch's folder is allowed, and one to `events.jsonl` at the top is refused | O43 | yes |
| C57 | new, run after the rebase on #1207: in a shared folder, `11-aaa` at 4 of 4 is refused after a rename to `22-ccc`, and a branch in the `main` checkout is refused after a rename to `scratch` | O44 | |
| C58 | new: `status --json` lists each reason in C41 under `uncounted_approvals`, and the list is empty when every approval counts | O32 | yes |
| C60 | new: for a reused name with an old grant, `wfctl auto-approve` prints the two lines in `contracts/cli-output.md` and nothing else about the mode | O32 | yes |

For O23, C6 and C28 cover the rename, C29 the restart, C30 the rebase, and C9 and
C11 the upgrade.

C6, C7, C9, C13, C19, C24, C26, C37, C38, C40, C46, C51, C52, and C57 pass today. They guard behavior that a partial
version of this change breaks. In a scratch copy that changed only
`resolve_agent_dir`, the count in C6 went from 4 to 0.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C25, for an empty variable and a branch name with `/` |
| P2 silence reads as success | C10, C17, C20, C39, C41, C48, C53 |
| P3 presence or a count stands in for the condition | C9, C12, C51, C52 |
| P4 two components disagree on one fact | C15, C26 |
| P5 a gate trusts an input its actor can change | C6, C8, C57. The record accepts a different folder and deleted old rounds (E8, T2) |
| P6 a fallback inherits another's state | C1, C2, C3, C11, C28, C31 to C36, C50 |
| P7 a shipped step can't be invoked | no: the change adds no command or skill step |
| P8 a second host behaves like the first | no: the lookups read an environment variable and don't depend on the agent or the shell |
| P9 an install leaves state behind | C11, C16, C19, C34, since state from an older wfctl stays in the folder |
| P10 a malformed value crashes | C54 |
| P11 instructions contradict the code | C45 for the three skill files that describe the shared handoff. The docs that describe the variable are checked in review |

## Escalations

- E1  The spec didn't say whether a branch that reuses a deleted branch's name
      keeps its approvals. Decides: maintainer. Held: no test stated an outcome.
- E2  The spec didn't say whether a rename to another issue's number may restore
      rounds. Decides: maintainer. Held: no test stated an outcome.

## Assumptions

- The cases marked `yes` under `Fails before` come from the live check in #1212
  and from reading the code. Each one is confirmed when its test is committed
  failing.
- Most of the 388 tests that failed in a rough version fail because of their
  fixtures. Each is sorted during implementation, and a regression gets a fix in
  the code rather than a changed test.
- C20 and C21 are written against the code on `main`, which has #1199. If #1182
  merges first, they're rerun after the rebase.
- #1207 merges first. C57 relies on its check of a branch's earlier names, and if
  C57 fails on top of it, this PR doesn't merge until the two branches settle why.

## Completion criteria

1. Every planned case passes, and no assertion changes in the tests C22 names.
2. `uv run wfctl verify` passes on the committed code, and the output of C27 and
   the results of C43, C45, and C49 are in the PR.
3. The PR lists how many of the 388 failures were fixture changes and how many
   were regressions.
4. After the rebase on #1207, its round tests and C57 pass on this branch.

## Assessment

Verdict: gaps

- TR-028 (MAJOR) O31 and C53: a failed save can pass with no message, and a save that fails halfway isn't tested.
- TR-029 (MAJOR) O26, O32, and C54: an invalid `sign-off.json` isn't tested against the new read in `wfctl status`.
- TR-030 (MAJOR) O25, O31, and C40: no case checks that `review sign-off --branch` uses the named branch's ID.
- TR-031 (MINOR) C22, C55, and completion criterion 1: C55 changes a test that C22 says won't change.

Reviewed: test-plan.md (planned part) 970f19dc6ae7c7ef9633cfcf76ce222cf4304e6c on 2026-12-15T15:06Z

## Open clarifications

- E1 answered: maintainer: tie auto-approve and a sign-off's extra rounds to a
  branch ID in #1212, including the effect on the default setup (relayed by the
  orchestrator session, 2026-12-15)
- E2 answered: maintainer deferred to #1207, which stops a rename to another
  issue's number from restoring rounds (relayed by the orchestrator session,
  2026-12-15)

## Implementation

Pending: implementation hasn't started.
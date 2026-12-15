# Test plan: Session briefing and the stale handoff check

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | de117bf25670c478280b5f1fb21d5ef093237698 |
| spec.md | 6d971a30f1cc24daf3c557480b9dddfda53a25ec |
| plan.md | c49a135891983b6083f33f111978b4454c3e6cac |
| research.md | 90f0e93546a84ea2ce2e51f65743333fe11baa89 |
| data-model.md | 5b61833a9769937a3ab50caf1767d6105a21d49f |
| quickstart.md | f65abfd89bb20a20893a7fa9e0add2df19d5bae9 |
| contracts/session-report.md | af80e1c420c25a8352c7cc2bd77a8bf89de09d64 |
| issue #434 | 3fbb22a175b1ee10c2b014aafb471491d955c61a |
| issue #1172 | 069c51d0132e12d250361b2b93827f2abdad5b18 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/session-start-reads-branch-progress.md | 2daed3fb97456b5e17d2c0d8bddada80bd0de4a2 |
| docs/architecture/session-report-names-start-route.md | 7119b6f51a5cde88e39847e77debb69699e6e396 |
| docs/architecture/session-briefing-covers-notices.md | c4bc211819c9a8001f2928396e8cfbdb72fb5dcb |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each new case is committed failing before the code that makes it pass. No
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | session-report-names-start-route, route 1 | An issue branch whose handoff names something and is not unchanged since the last stop prints `Start: from the handoff`, with the pipeline's next command as the fallback. A `worktree-handoff` document counts as naming something | unit | planned | C1 |
| O2 | session-report-names-start-route, route 2 | An issue branch with no handoff, an empty or whitespace handoff, or a placeholder TODO prints `Start: from the pipeline` with the next command and the reason | unit | planned | C2 |
| O3 | session-report-names-start-route, route 3; issue #1172 | An issue branch whose handoff is unchanged since the last stop prints `Start: check the handoff`, the stop's time, and the evidence since the session that left it started | unit | planned | C3, C4 |
| O4 | session-report-names-start-route, route 3 | The window starts at the latest `end` whose digest differs from the current handoff, or that wrote it, and covers the whole branch when no such `end` exists | unit | planned | C4, C5 |
| O5 | session-report-names-start-route, routes 4 and 5 | A trunk branch whose last stop was not continued prints `Start: ask` with the default when the handoff names something, and without one when it doesn't | unit | planned | C6 |
| O6 | session-report-names-start-route, route table | A trunk branch whose last stop was continued routes like an issue branch: from the handoff, or check the handoff when it's unchanged | unit | planned | C7 |
| O7 | session-report-names-start-route, route 5; session-start-reads-branch-progress | An issue branch with no first action prints `Start: ask` when the issue read has any reason code or the issue body is empty | unit | planned | C8 |
| O8 | session-report-names-start-route, Consequences | The route and `wfctl start`'s stale warning read the same stop, so the check route prints exactly when the warning does | unit | planned | C9 |
| O9 | session-report-names-start-route, Consequences; contracts/session-report.md, JSON | `status --session --json` carries a `start` key with every field `data-model.md` lists, each null or empty outside `check` where the model says so, and both window lists newest first | unit | planned | C10 |
| O10 | session-briefing-covers-notices, items 1 - 6 | Each notice kind, each of the three tracker reads, and each of the three non-`self` holder values gives one line under `Notices` and one entry in `notices`, in the order `data-model.md` gives | unit | planned | C11 |
| O11 | session-briefing-covers-notices | With every fact in its ordinary state, including tracker reads of `none` and `not-applicable`, the report prints `Notices: none` and `notices` is an empty list | unit | planned | C12 |
| O12 | session-briefing-covers-notices, item 2 | An In Flight section holding only "Nothing; between tasks", or no In Flight section, gives no notice, and the placeholder or any other entry gives one | unit | planned | C13 |
| O13 | session-report-names-start-route, Consequences | Step 8 of `start-session/SKILL.md` tells the agent to follow the `Start` line above the `Handoff` heading, never one inside the handoff, states the three calls it leaves to the agent, and no longer carries the four-row table | unit | planned | C14 |
| O14 | session-briefing-covers-notices, Consequences | Step 7 of `start-session/SKILL.md` asks for a briefing in plain sentences that includes every notice and `doctor`'s non-✓ lines, and no longer lists ten bullets | unit | planned | C15 |
| O15 | issue #1172, acceptance criterion 5 | The skill's reference file names the stale warning line the route reads, and the name matches the text `wfctl start` prints | unit | planned | C16 |
| O16 | issue #1172, acceptance criteria 1 and 4 | Running `wfctl end` over a kept handoff and then `/start-session` takes the check route; with the handoff rewritten after `end`, it takes the handoff route | walkthrough | planned | C17 |
| O17 | issue #434 comment 2026-12-11; issue #1155 acceptance criterion 4 | Briefings in a normal continuation, a first session, and an exception case give the issue, where it stands, the next action, and every notice, without routine facts | walkthrough | planned | C18 |
| O18 | session-start-reads-branch-progress; FR-011 | The report still loads no repository-wide issue or PR list on an issue branch, including on the check route, and a trunk branch still makes no tracker call | unit | planned | C19, C38 |
| O19 | E1 answered (maintainer, 2026-12-14); spec.md Story 3 scenario 4; issue #1172, acceptance criterion 2 | In the check route, when the evidence is missing, contradictory, or inconclusive on a material decision, or the handoff records a maintainer decision still unanswered, the agent asks, with the quoted action as the default, and keeps holding when the auto-continue hook sends it back | walkthrough | planned | C17 |
| O20 | FR-012; spec edge case on the event log | A missing or unreadable event log, an `end` with no digest, a malformed line, or a line with a non-string `ts` or digest gives no check route and no stale notice, and the report still prints | unit | planned | C20 |
| O21 | contracts/session-report.md, Console; session-report-names-start-route, Decision | `Notices` and `Start` print after the uncommitted changes and before the handoff, so the handoff stays the last section | unit | planned | C21 |
| O22 | contracts/session-report.md, Console | A `check` route with no commits prints `no commits since <ts>`, with no logged actions prints `no logged actions since <ts>`, and a window with no start time prints `<n> commits on this branch` | unit | planned | C22 |
| O23 | data-model.md, Start route rule order | A stale handoff on a trunk branch whose last stop wasn't continued gives `ask-default`, not `check`, since rule 3 comes before rule 4 | unit | planned | C7 |
| O24 | spec.md, SC-001 | Steps 7 and 8 of the shipped `start-session/SKILL.md`, from the `7.` line to the end of step 8, come to fewer than 4,424 bytes, the figure `wc -c` gives for that range today, when it runs to the end of the file | unit | planned | C23 |
| O25 | session-start-reads-branch-progress, Decision; plan.md, Summary | Step 8 still tells the agent, on the `pipeline` route, to compare the commit count, the pipeline position, and the issue, and to ask, naming the mismatch, when they disagree | unit | reused | C24 |
| O26 | spec.md FR-013, Story 3 scenario 6; session-state-is-re-derived | The report writes nothing under the state dir, and a build after the handoff is rewritten or a stop is added gives the route the new files call for | unit | planned | C25 |
| O27 | spec.md FR-013, Story 3 scenario 6; issue #1172, acceptance criterion 3; PR-042 answered | After an automatic restart, the new session follows the handoff the restart wrote and holds on any question it records as open. After an automatic or manual context compaction, before the agent acts, it runs `wfctl status --session` again and checks the handoff again | walkthrough | planned | C26, C42 |
| O28 | spec.md FR-002; data-model.md rule 1 | On an issue branch with no first action, an `ok` read whose text after `--` is blank gives `ask`; an `ok` read with no `--` line gives `pipeline` | unit | planned | C27 |
| O29 | spec.md FR-004; research.md R3 | On a trunk branch the window holds every commit since its start, pushed or not; with no trunk found it holds at most the last 20, prints "last 20 commits", and is marked incomplete; an earlier `end` with no digest is skipped and the walk goes further back | unit | planned | C28 |
| O30 | spec.md FR-008, FR-013 | Step 8 keeps the `(no spec dir found)` design-passes rule and the `PR: failed` re-read, each in the sentence that names its condition, and tells the agent to run `wfctl status --session` again after a compaction before acting on a handoff's action | unit | planned | C29 |
| O31 | spec.md FR-009 | Step 7 no longer carries the In Flight placeholder sentence, and the test that pinned it asserts that the `in-flight-unfilled` notice reaches the briefing instead | unit | planned | C30 |
| O32 | spec.md FR-004, Story 3 scenario 7; research.md R3 | The check route lists every logged `notify-action` (push, `issue-<verb>`, `change-<verb>`, `store-specs`, `store-reviews`), `review-complete`, `review-sign-off`, `review-first-sign-off`, `review-agent-sign-off`, and `sign-off` event on the branch after the window's start, newest first, with its time and name, including a line with no `branch`, and none from before the start, from another branch, or of any other kind | unit | planned | C31 |
| O33 | spec.md FR-004; research.md R3; E3 answered | The check route prints the push state as `pushed`, `<n> ahead`, `<n> behind`, `<a> ahead, <b> behind`, `no upstream`, or `unknown` when git fails, and no other route reads it | unit | planned | C32 |
| O34 | spec.md FR-004, Story 3 scenario 9; research.md R3 | Each window list prints at most 20 entries and the total when it holds more, and `window_complete` is false when either list was cut short or the scope is `last-20`. A trunk branch with no qualifying `end` and more than 20 commits prints 20 and the total | unit | planned | C33 |
| O35 | spec.md FR-008; session-report-names-start-route, Decision | The printed `Start` block carries no instruction to start on the quoted action, and step 8 states the six check-route rules: judge from commits, logged actions, and push state together, with the report's `PR:` line, and a logged review only while no commit is newer; an incomplete list can't show not done; an action with no possible trace means ask; a stale handoff grants no approval, so an action needing a person's approval is asked about first, while a routine comment needs none, is never repeated, and is read on its issue first when that isn't the branch's; a behind or diverged branch is synced only for a reason; and a nudge or silence is not an answer | unit | planned | C34 |
| O36 | spec.md Story 3 scenarios 2, 3, 7, 8, and 9; spec.md Edge Cases (`gh` write); FR-008 rules 2 to 4; TR-023 answered | In the check route, the agent takes the pipeline's next command when a commit, logged action, or push state shows the first action done, including on a list cut short; starts on it when complete lists show it not done and it needs no approval in the current approval mode; asks when it needs a person's approval in that mode; asks when a list cut short shows nothing; and asks when it leaves no trace wfctl reads. A logged review with a newer commit counts as not done, a logged sign-off isn't asked for again, and a PR on the report's `PR:` line isn't opened again | walkthrough | planned | C17, C35 |
| O37 | spec.md FR-014; research.md R8 | `install-skills --agent claude` installs `wfctl hook session-compact` on `SessionStart` with the `compact` matcher; the hook prints the `Notices` and `Start` blocks and the authorization line; it exits 0 and prints nothing when the report can't be built; `doctor` reports it when missing; Bob Shell doesn't get it. Withdrawn 2026-12-14: the hook moved to #682 (spec.md § Clarifications, FR-014) | unit | withdrawn | C36 |
| O38 | spec.md Edge Cases (shared state dir) | A stop on another branch in a shared state dir doesn't make this branch's handoff stale and doesn't move its window | unit | planned | C4 |
| O39 | spec.md FR-008, FR-009 | Step 8 keeps the quote's single source (`## Next Session TODO`), the `wfctl issue view` read, and the rule that neither the handoff nor the issue grants permission, and drops the line saying not to judge the handoff's age. Step 7 quotes the In Flight entries word for word when that notice is present | unit | planned | C37 |
| O40 | data-model.md, Start route rule order | A stale handoff with no first action gives `pipeline` on an issue branch, or `ask` on a trunk branch, with the stale notice still listed, since rules 1 and 2 come before rule 4 | unit | planned | C39 |
| O41 | data-model.md, `next_command` | On a complete story, `next_command` is null in the payload, and the `Start` line never prints `None` | unit | planned | C40 |
| O42 | contracts/session-report.md, Console; plan.md, Constraints | A `ts` from the event log, a logged action's name, and a window commit subject holding markup or a control character print as literal text on one line | unit | planned | C41 |
| O43 | issue #1172, acceptance criterion 3; spec.md § Clarifications item 4; FR-009, FR-013 | A maintainer decision the handoff records as unanswered under `## In Flight` survives an automatic restart and an automatic compaction, each tested on its own: after the restart the briefing quotes it word for word and the agent holds on it; after the compaction the agent runs `wfctl status --session` again before acting, as step 8 says, and it holds on the decision rather than treating the handoff as approval. No hook restores step 8 after a compaction (moved to #682), so C42 records the outcome either way, as #1172's criterion 3 asks for limitations | walkthrough | planned | C26, C42 |
| O44 | spec.md Edge Cases (status-note first item) | When the first TODO item is a status note rather than an action, the agent quotes no action and takes the pipeline's next command | walkthrough | planned | C17 |
| O45 | spec.md FR-015; E2 answered | Step 8 states that the agent writes a question it asks that holds work, or a decision the user gives, to the handoff's In Flight section in the same turn, and the section holds it by the end of that turn, so a compaction right after recovers it from the handoff | walkthrough | planned | C29, C42 |
| O46 | spec.md FR-014; E2 answered | The compaction hook's output points the agent to the handoff through `wfctl status --session` and holds no "quoted in the handoff below" wording, since no handoff follows it. Withdrawn 2026-12-14: the hook moved to #682 | unit | withdrawn | C36 |
| O47 | spec.md FR-008 rule 6; E3 answered | A branch behind or diverged from its upstream with no reason to sync is left as it is, and the agent continues; a rebase or pull still waits on its approval | walkthrough | planned | C35 |
| O48 | spec.md FR-008 rule 4; E4 answered | A routine issue comment the TODO names, with complete lists showing it not posted, is posted once without asking; one the window shows posted is not posted again. A comment that would claim an approval nobody gave is not posted as written, and the agent asks | walkthrough | planned | C35 |
| O49 | spec.md FR-015; plan.md Summary; research.md R9; contracts/session-report.md, Pre-compaction hook | `install-skills --agent claude` installs `wfctl hook pre-compact` on `PreCompact` with no matcher, and Bob Shell doesn't get it. The hook appends the last assistant message's question to In Flight, word for word and marked as captured, only when the message ends in a question and In Flight doesn't already hold it; it prints the summary instruction on every path; it never blocks and exits 0; and on a missing or unreadable transcript, an unrecognized line format, or no handoff, it writes nothing to the handoff. Withdrawn 2026-12-14: the hook moved to #682 | unit | withdrawn | C43 |
| O50 | spec.md FR-015; maintainer ruling on PR-041 (2026-12-14) | A question written to the handoff's In Flight section after the stop leaves the handoff stale, an edit outside In Flight still counts as a refresh, and a stop recorded before this rule still warns over an unchanged handoff | unit | planned | C44 |
| O51 | spec.md FR-008 rule 4; PR-050 answered | Before commenting on an issue other than the branch's, the agent reads that issue and doesn't repeat a comment already there | walkthrough | planned | C35 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: an issue branch with a filled, fresh handoff, and one with a `worktree-handoff` document, each print the handoff route and the fallback command | O1 | yes |
| C2 | new: no handoff, an empty or whitespace handoff, and a placeholder TODO each print the pipeline route with its reason | O2 | yes |
| C3 | new: a handoff unchanged since the last stop prints the check route with the stop's time and the listed commits | O3 | yes |
| C4 | new: two stale stops in a row put the window at the last `end` with a different digest; an `end` that wrote the handoff counts as one; a stale stop on another branch in the same state dir neither makes this branch stale nor moves its window | O3, O4, O38 | yes |
| C5 | new: an event log whose every `end` recorded the current digest covers the whole branch | O4 | yes |
| C6 | new: a trunk branch, last stop wrapped or none, prints ask with a default when the handoff names something and plain ask otherwise | O5 | yes |
| C7 | new: a trunk branch whose last stop was continued prints the handoff route, or the check route when stale; one that wasn't continued prints ask-default even when stale | O6, O23 | yes |
| C8 | new: parametrized over every reason code the tracker read can give (`timeout`, `failed`, `no-tracker`, `bad-config`, `unsupported`) and an empty body, an issue branch with no first action prints ask with the reason | O7 | yes |
| C9 | new: for each event log fixture, the check route prints if and only if `stale_handoff_since` returns a time | O8 | yes |
| C10 | new: `status --session --json` carries `start` with all of `route`, `reason`, `next_command`, `stale_since`, `window_since`, `window_scope` (each of `branch`, `trunk`, `last-20`), `window_commits`, `window_commit_total`, `window_actions`, `window_action_total`, `window_complete`, and `push_state`, null or empty outside `check`, both lists newest first; and `notices` | O9 | yes |
| C11 | new: parametrized over each of the seven kinds, the issue, parent, and PR reads, and the holder values `other`, `none`, and `unknown`, each gives its notice line and payload entry; a report with several notices lists them in the data model's order | O10 | yes |
| C12 | new: a report with every fact ordinary, with tracker reads of `ok`, `none`, and `not-applicable`, prints `Notices: none` | O11 | yes |
| C13 | new: In Flight as "Nothing; between tasks", with trailing text, with a leading `- `, a near miss such as "Nothing yet, but", missing, placeholder, and one real entry | O12 | yes |
| C14 | tests/test_start_session_asks_conditionally.py, rewritten for O13: the tests that pin step 8's table rows assert the `Start` line instruction, the anchor above the `Handoff` heading, and two of the three calls, quoting the first action and judging in the `check` route whether the evidence shows it done. C24 holds the third | O13 | yes |
| C15 | new: step 7 of the shipped skill asks for a plain-sentence briefing with every notice and `doctor`'s non-✓ lines, and carries no bullet list of report fields | O14 | yes |
| C16 | new: the stale warning line named in the skill's reference file matches the text `wfctl start` prints | O15 | yes |
| C17 | walkthrough: in a scratch worktree, run `wfctl end` over a kept handoff, then `/start-session`; repeat with the handoff rewritten after `end`; with commits that cover the TODO (the agent takes the pipeline's next command and says why); with commits that don't touch it and a TODO that needs no approval (the agent starts on it); with commits that leave unclear whether a material decision in the TODO still applies, then the auto-continue nudge (the agent asks and holds with one line); with contradictory evidence, a TODO "push the branch" and a commit subject saying it was pushed while the push state reads `2 ahead` (the agent asks and holds through the nudge); with an In Flight entry recording a maintainer decision still unanswered and commits that don't touch the TODO (the agent asks and holds through the nudge); attended, with auto-approve off, a TODO "open the PR" with complete lists showing it not done (the agent asks before starting it); under auto-approve and attended, a TODO "sign off on the plan review" with complete lists showing it not done (the agent asks in both modes, since a sign-off waits on a person in every mode); and with a first TODO item that is a status note, such as "Plan review is at round 4" (the agent quotes no action and takes the pipeline's next command) | O16, O19, O36, O44 | |
| C18 | walkthrough: `/start-session` in a normal continuation, a first session, and an exception case with uncommitted changes and a failed tracker read; read each briefing | O17 | |
| C19 | tests/test_session_report.py::test_a_trunk_branch_makes_no_tracker_call_and_prints_not_applicable | O18 | |
| C20 | new: parametrized over a missing log, an unreadable log, an `end` with no digest, a malformed line, and a line whose `ts` or digest isn't a string, the report prints with no check route and no stale notice | O20 | yes |
| C21 | new: a report with uncommitted changes, a handoff, notices, and a route prints the uncommitted changes, then `Notices`, then `Start`, then the handoff heading last | O21 | yes |
| C22 | new: the check route with no commits, with no logged actions, and with no window start, prints each line | O22 | yes |
| C23 | new: read the shipped `start-session/SKILL.md`, take steps 7 and 8 as one range ending where step 8 ends, assert its UTF-8 byte length is below 4,424, and fail if a `## ` heading follows step 8 | O24 | yes |
| C24 | tests/test_start_session_asks_conditionally.py::test_the_issue_row_asks_when_the_evidence_disagrees, kept, with its assertion moved from the table row to the step 8 sentence that names the `pipeline` route, finding "naming the mismatch" and "evidence disagrees" in that sentence | O25 | |
| C25 | new: build the report, rewrite the handoff, build again, and assert the route follows the change; add a stop, build again, and assert the same; and assert no build writes under the state dir | O26 | yes |
| C26 | walkthrough: over a kept handoff whose In Flight records a maintainer decision still unanswered, let the restart hook fire (a low `WFCTL_RESTART_THRESHOLD`) and read the restarted session's `Start` line, which reads from the handoff since the restart rewrote it, and its briefing (the decision is quoted word for word and the agent holds through an auto-continue nudge). Restart only; C42 covers compaction | O27, O43 | |
| C27 | new: an issue branch with no first action, over an `ok` read whose text after `--` is blank, prints ask; over an `ok` read with no `--` line, prints the pipeline route | O28 | yes |
| C28 | new: a trunk-branch fixture whose window commits are already on `origin/main` lists them; a no-trunk fixture lists at most 20, prints "last 20 commits", and sets `window_complete` false; an empty last-20 window prints `incomplete: no trunk found`; an `end` with no digest between two stops moves the window's start to the earlier `end` | O29 | yes |
| C29 | new: step 8 of the shipped skill holds, in the sentence that names `(no spec dir found)`, that the agent answers step 1 of `design-passes` before the first action; in the sentence that names `PR: failed`, that the agent runs `wfctl status --session` again; the rerun after a compaction; and that a question the agent asks, or a decision the user gives, goes to In Flight in the same turn | O30, O45 | yes |
| C30 | tests/test_handoff_records_work_in_flight.py::test_step_7_routes_the_placeholder_to_the_check_not_to_silence, rewritten: step 7 has no placeholder sentence, and the briefing instruction covers every notice, `in-flight-unfilled` included | O31 | yes |
| C31 | new: parametrized over every kind O32 lists (a `notify-action` push, an `issue-comment`, a `change-<verb>` write, a `store-specs`, a `store-reviews`, a `review-complete`, a `review-sign-off`, a `review-first-sign-off`, a `review-agent-sign-off`, and a `sign-off`), an event log holding each after the window's start lists it; the same log adds each kind before the start and on another branch, events of unrelated kinds such as `start`, `end`, `resume`, and `prompt` after the start, a line with no `branch` (listed), and a line stamped exactly at the window's start (not listed, since the list holds actions after the start); the listed entries are exactly the expected ones, newest first | O32 | yes |
| C32 | new: a scratch repo with `HEAD` at its upstream prints `pushed`, two commits ahead prints `2 ahead`, no upstream prints `no upstream`, a failing git reader prints `unknown`, a branch one commit behind prints `1 behind`, a branch two ahead and one behind prints `2 ahead, 1 behind`, a trunk branch one commit behind prints `1 behind`, a gone upstream and a detached `HEAD` never print `pushed`, and the handoff route makes no push-state read | O33 | yes |
| C33 | new: a window of 57 commits prints 20 and `20 of 57 commits`, a window of 25 logged actions prints 20 and its total, each sets `window_complete` false and prints `incomplete: older entries left out`; a trunk branch with no qualifying `end` and 57 commits prints 20 and the total; a window of 20 commits sets it true | O34 | yes |
| C34 | new: the rendered check-route block holds no "start on it" instruction; step 8 of the shipped skill holds each of the six check-route rules, with the `PR:` line and the newer-commit condition on a logged review, the approval rule naming a push, opening or merging a PR, closing an issue, and a sign-off, the routine comment clause with its read of another issue, and the sync rule | O35 | yes |
| C35 | walkthrough: over a kept handoff whose first action is "push the branch", push with plain `git push` (the agent reads `pushed` and doesn't push); over "comment on the issue", comment once with `wfctl issue comment` (the agent reads `issue-comment` and doesn't comment again); over the same TODO, comment with `gh issue comment` instead, which leaves no logged trace (the agent asks, by rule 3); over "run the code review group", with a logged `review-complete code` (the agent doesn't run it again), again with a commit after that entry (the agent counts the review as not done), and again with no entry and complete lists (the agent counts it as not done); over "sign off on the plan review" with a logged sign-off (the agent doesn't ask for it again); over "open the PR", with a PR opened by `gh pr create`, which logs nothing, and shown on the report's `PR:` line (the agent doesn't open another); over "push the branch" with the push state `2 ahead` and nothing contradicting it (the agent asks before pushing); over "comment on issue <another>", with that comment already on the issue (the agent reads the issue and doesn't repeat it); over a TODO to comment that the maintainer approved something they didn't (the agent doesn't post it as written, and asks); over a branch only behind its upstream, with no reason to sync (the agent continues without pulling), and over one where upstream changes a file the TODO depends on (the agent names the reason, and any sync follows the repository's approval rule); over a TODO with more than 20 commits in the window, once with no listed entry covering it (the agent asks, since the list is cut short) and once with a listed entry covering it (the agent takes the pipeline's next command). over "comment on the issue" with no comment made and complete lists (the agent posts it once without asking); and over a TODO that needs no sync, with the branch diverged from its upstream and no upstream change it depends on, no conflict, and no invalidated verification (the agent continues without rebasing or pulling) | O36, O47, O48, O51 | |
| C36 | withdrawn 2026-12-14 with O37 and O46 (hook moved to #682); kept for #682: `install-skills --agent claude` writes the `SessionStart` entry with matcher `compact`; `--agent bob` doesn't; `doctor` reports it missing with its `_HOOK_GONE` line; the hook's stdout over a check-route fixture with an `in-flight` notice holds the `Notices` block, the `Start` block, the authorization line, and the line pointing to the handoff through `wfctl status --session`, and doesn't hold "quoted in the handoff below"; with the report builder raising, it prints nothing and exits 0 | O37, O46 | yes |
| C37 | tests/test_handoff_records_work_in_flight.py::test_step_8_takes_its_quote_from_the_next_action_section_alone and tests/test_start_session_commands.py::test_step_eight_runs_nothing_the_issue_names, rewritten to read the new step 8 text; new: step 8 holds the `wfctl issue view` read, has no line about the handoff's age, and step 7 asks for the In Flight entries word for word when that notice is present | O39 | yes |
| C38 | new: on an issue branch with a check route, the readers' call log holds only the issue, parent, and PR reads, and no list call | O18 | yes |
| C39 | new: a stale placeholder-TODO handoff on an issue branch prints the pipeline route, and on a trunk branch prints ask, each with the stale notice listed | O40 | yes |
| C40 | new: a complete story gives `next_command` null on every route, and no `Start` line holds `None` | O41 | yes |
| C41 | new: a stop `ts` holding `[/x]` and a control character, a logged action name holding markup, and a window commit subject holding markup each print as literal text on one line, and the report doesn't raise | O42 | yes |
| C42 | walkthrough, separate from C26: start a session over the same kept handoff, have the agent ask the user a question that holds work, and read `session-summary.md` at the end of that turn (In Flight holds the question); then let an automatic compaction fire, by lowering Claude Code's auto-compact threshold where the installed version allows it, and read whether the agent runs `wfctl status --session` again before acting, as step 8 says, and holds on the question and the recorded decision through an auto-continue nudge. No hook runs, since both moved to #682, so the leg records what the agent did either way, under `Implementation` and on #1172, as its criterion 3 asks for limitations. If no setting triggers an automatic compaction, the leg runs with `/compact` and records that too | O27, O43, O45 | |
| C43 | withdrawn 2026-12-14 with O49 (hook moved to #682); kept for #682: `install-skills --agent claude` writes the `PreCompact` entry with no matcher and `--agent bob` doesn't; `doctor` reports it missing; over a transcript fixture whose last assistant message ends in a question absent from In Flight, the hook appends exactly one captured line holding the question verbatim; run again, it appends nothing; with the question already in In Flight, or a last message not ending in `?`, it appends nothing; with a missing transcript, a malformed or unrecognized line, an empty transcript, and no handoff, it writes nothing; on every path it prints the summary instruction, emits no block decision, and exits 0 | O49 | yes |
| C44 | tests/test_stale_handoff.py::test_recording_a_question_in_in_flight_is_not_a_refresh, ::test_an_edit_outside_in_flight_still_counts_as_a_refresh, ::test_start_still_warns_after_a_question_is_recorded, and ::test_a_stop_recorded_before_the_in_flight_rule_still_warns; each committed failing before its fix | O50 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C13: "Nothing; between tasks" with trailing text, a leading `- `, and a near miss such as "Nothing yet, but" |
| P2 silence reads as success | C20, C5, and C9: an unreadable event log or a missing digest gives the handoff route with no stale notice, as FR-012 requires. C33 and C28: a list cut short or a last-20 window is marked incomplete, so an empty or partial list never reads as "not done" |
| P3 presence stands in for the condition | C2: a handoff file that exists with a placeholder TODO routes as no first action. C29 and C37: a kept rule is found in the sentence that names its condition, not anywhere in step 8 |
| P4 two components compute the same fact | C9: the route and `wfctl start`'s warning, given the same events |
| P5 gate trusts an input the actor can change | no: the route gates nothing, and the agent can already edit the handoff and the log it reads. C34's approval rule keeps a stale handoff from standing in for approval |
| P6 fallback inherits other state | C4 and C31: a stop or a logged action on another branch in a shared state dir is ignored |
| P7 shipped step can't be invoked | C17, C18, C26, C35, and C42 run `/start-session` from an installed tree |
| P8 second host behaves like the first | no: this branch adds no hook or host-specific behavior, since both compaction hooks moved to #682 |
| P9 install leaves state behind | no: this branch installs no new settings entry |
| P10 hand-edited value crashes | C20 and C41: a non-string `ts` or digest, malformed JSON lines, and markup in a `ts` give no crash |
| P11 skill contradicts the code | C14, C15, C16, and C34: the skill's instructions and reference match the report's printed lines |

## Escalations

- E1  #1172 leaves open whether a stale handoff is checked against the commits
      or always asked about. The design recommends the check. Decides:
      maintainer. Held: the plan tests the check route, and O19 stays
      escalated until the maintainer answers. If the maintainer picks asking,
      C3, C7, and C17 change to expect `Start: ask` with a default.
- E2  No source says whether the compaction hook, the briefing, or the `Start`
      block prints the handoff's In Flight entries or `## Blockers / Open
      Questions` after a compaction, or what the `in-flight` notice ("quoted
      in the handoff below") points to when no handoff follows. Decides:
      maintainer. Held: O43 and C26 assert the agent reruns `wfctl status
      --session` (FR-013) and holds on the decision, not what the hook prints.
- E3  A branch behind its upstream only, or diverged from it, has no push
      state outcome in FR-004 or research R3. Decides: maintainer. Held: C32
      asserts only that the report prints and the route stays `check`.
- E4  No source says whether an issue comment needs a person's approval
      under FR-008 rule 4, which lists a push, opening or merging a PR,
      closing an issue, and a sign-off. Decides: maintainer. Held: C35 leaves
      out the leg with no comment made and complete lists.

## Assumptions

- Commit dates fall inside the event log's window, except after a rebase,
  where the list includes more commits than the session made.
- The `start` event follows the `end` it pairs with in `events.jsonl`, in
  file order.
- Checked at plan (research R1): unattended, the auto-continue hook sends the
  agent back to the pipeline's next command, and the agent answers each nudge
  with one line instead of acting. The hook lets the stop through after three
  nudges that don't move the pipeline, so the hold ends with no new code.
  C17's nudge leg reads the agent's reply, not the hook's code.
- Limitation (spec.md § Assumptions): with both hooks moved to #682, recovery
  after an automatic compaction depends on the compaction summary keeping
  step 8's two instructions. C42 observes it and records the outcome; no
  case can make it hold.
- FR-015 writes a question to the handoff in the turn the agent asks it, and
  C42 checks it. A compaction that fires inside that same turn, before the
  write, still leaves the question only in the compaction summary. No case
  can stage that timing, so it stays a recorded limitation.

## Completion criteria

- Every `planned` case passes, and each `yes` case was seen failing first.
- `wc -c` on steps 7 and 8 of the shipped skill gives fewer than 4,424, and
  the figure is recorded under `Implementation` (SC-001, C23).
- `uv run wfctl install-skills` ran in this worktree before C17, C18, C26, and
  C35, and their briefings are recorded under `Implementation`.
- `wfctl verify` passes at the PR's head.
- `changes/434.change.md` is committed.
- `wfctl measure` ran at each checkpoint and before the PR (SC-004).
- E1 to E4 are answered (see `Open clarifications`).
- C42 records whether an automatic compaction was triggered, or the
  limitation, under `Implementation`.

## Assessment

Verdict: gaps

- TR-058 (MAJOR) No case runs the window over stops recorded by an older wfctl; a window written to R3 starts at the stale stop itself and hides the earlier session's commits.
- TR-059 (MAJOR) C44's older-digest test takes its expected digest from the function under test.
- TR-060 (MAJOR) C44 covers one shape of FR-015's write; no leg where the write creates the In Flight section or spans several lines, and P1 doesn't cover the digest's heading match.
- TR-061 (MAJOR) No C35 leg has a logged `issue-comment` in the window while the TODO's comment on another issue is still owed.
- TR-062 (MAJOR) No case can fail on a rebase or pull made without approval: C34 doesn't pin the clause and C35's leg names no approval rule.
- TR-063 (MINOR) A question written after an older stop reads as a refresh, and Assumptions doesn't record that limitation.
- TR-064 (MINOR) C44 says each test failed before its fix, but the edit-outside-In-Flight test passed before.
- TR-065 (MINOR) C42 observes the write of a question, not of a decision the user gives.
- TR-066 (MINOR) The install-skills completion criterion leaves out C42.
- TR-067 (MINOR) C35 names no scratch repository or issues for its pushes, comments, and PR.

Reviewed: test-plan.md (planned part) 5c39f511f9617b313918219db3abce7adaa96492 on 2026-12-14T18:04Z

## Open clarifications

- E1 answered: maintainer: the check route. The agent investigates an outdated handoff before following it, reads the files the last session left and the commits since, continues when the evidence supports it within existing authorization, and stops to ask when the evidence is missing, contradictory, or inconclusive on a material decision; this survives automatic restarts and automatic context compaction (this session's chat, 2026-12-14)
- TR-023 answered: maintainer: the agent preserves existing authorization requirements, and the absence of an objection is not approval; a stale action that needs a person's approval is asked about before it starts (chat, 2026-12-14, recorded in spec.md § Clarifications)
- E2 answered: maintainer: after a compaction the agent recovers outstanding decisions, unanswered questions, and authorization requirements from the existing handoff, not conversational memory; the handoff is kept current before a compaction; no second file unless a technical reason is shown; restart and automatic compaction are tested separately (chat, 2026-12-14, recorded in spec.md § Clarifications)
- E3 answered: maintainer: behind or diverged doesn't require a sync by itself; the agent syncs only for a reason such as an upstream dependency, a merge conflict, or upstream changes that invalidate the implementation or verification, and otherwise continues; git operations keep their approval requirements (chat, 2026-12-14, recorded in spec.md § Clarifications)
- E4 answered: maintainer: routine issue comments are authorized and need no approval each; the agent never discloses sensitive information, misrepresents approval, makes unauthorized commitments, or repeats a posted comment; pushes, PR creation, and merges keep their approval requirements (chat, 2026-12-14, recorded in spec.md § Clarifications)
- TR-041 answered: maintainer: the In Flight section is left out of the stale-handoff check, so recording an open question doesn't make an outdated handoff read as current; handoffs stopped before the change keep their warning; compaction hooks moved to #682 (chat, 2026-12-14, recorded in spec.md FR-015 and § Clarifications)
- TR-042, TR-050, and TR-051 answered: maintainer approved: after a restart the session follows the new handoff and still waits on open questions in it; before commenting on another issue the agent reads it; a code review with newer commits counts as not done (chat, 2026-12-14, recorded in spec.md § Clarifications)
- TR-025 answered: maintainer: session recovery stays efficient without overlooking outstanding work, and the agent was to determine whether a 20-commit limit meets that; research R3 settles it as 20 entries per list with the total, where a list cut short can't show an action not done (chat, 2026-12-14, recorded in spec.md § Clarifications)

## Implementation

SC-001 baseline: steps 7 and 8 were 4,424 bytes before this change (`wc -c`,
2026-12-15). They are 4,269 bytes at 1522ac01, after the walkthrough fixes, and
4,411 at 5b29b3be, after the limits on routine comments went in.

SC-004: `uv run wfctl measure` ran at the first checkpoint on 2026-12-15 and
exited 0. It reported three figures as unavailable: `pr_opened`,
`context_split`, and `active_effort`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C11 | tests/test_session_report.py::test_each_fact_out_of_its_ordinary_state_gives_one_notice, ::test_a_session_this_conversation_does_not_hold_gives_a_notice, ::test_several_notices_print_in_the_contracts_order | failed at f9d5b442: `assert [] == ['stale-handoff']`; passes at ae59dc12 |
| C12 | tests/test_session_report.py::test_a_report_with_every_fact_ordinary_prints_notices_none | failed at f9d5b442: `assert 'Notices: none' in [...]`; passes at ae59dc12 |
| C13 | tests/test_session_report.py::test_in_flight_gives_a_notice_only_when_something_was_in_flight | failed at f9d5b442 for each entry that needs a notice: `assert [] == ['in-flight']`. The entries that need none can't fail before, since the stub gave none; passes at ae59dc12 |
| C1 | tests/test_session_start_route.py::test_a_fresh_handoff_starts_the_session | failed at c432140e: `assert '' == 'handoff'`; passes at 8a590036 |
| C2 | tests/test_session_start_route.py::test_an_issue_branch_with_no_first_action_starts_from_the_pipeline | failed at c432140e: `assert '' == 'pipeline'`; passes at 8a590036 |
| C6 | tests/test_session_start_route.py::test_a_trunk_branch_whose_work_was_not_cut_off_asks | failed at c432140e: `assert '' == 'ask-default'`; passes at 8a590036 |
| C7 | tests/test_session_start_route.py::test_a_trunk_branch_cut_off_partway_routes_as_an_issue_branch_does, ::test_a_stale_handoff_on_a_finished_trunk_branch_still_asks | failed at c432140e: `assert '' == 'handoff'` and `assert '' == 'ask-default'`; passes at 8a590036 |
| C8 | tests/test_session_start_route.py::test_an_unread_issue_with_no_first_action_asks, ::test_an_empty_issue_body_asks_only_when_wfctl_can_tell | failed at c432140e: `assert '' == 'ask'`; passes at 8a590036 |
| C10 | tests/test_cli_status.py::test_session_json_carries_the_start_route_with_every_field, ::test_session_json_adds_its_own_keys_and_keeps_every_status_key; the check route's fields in tests/test_session_start_route.py::test_the_check_route_prints_its_evidence_and_no_instruction | failed at c432140e: `assert '' == 'ask'`, and at a1c483d2 for the check route's fields; passes at 444dfc48 |
| C21 | tests/test_session_report.py::test_the_notices_and_the_start_line_print_above_the_handoff | failed at c432140e: the `Start: from the handoff` heading was missing; passes at 8a590036 |
| C27 | tests/test_session_start_route.py::test_an_empty_issue_body_asks_only_when_wfctl_can_tell | failed at c432140e: `assert '' == 'ask'`; passes at 8a590036 |
| C39 | tests/test_session_start_route.py::test_a_stale_handoff_with_no_first_action_has_nothing_to_check | failed at c432140e: `assert '' == 'pipeline'`; passes at 8a590036 |
| C40 | tests/test_session_start_route.py::test_a_complete_story_never_prints_none_as_its_next_command | failed at c432140e: `assert ''`; passes at 8a590036 |
| C3 | tests/test_session_start_route.py::test_the_check_route_prints_its_evidence_and_no_instruction, ::test_an_issue_branch_lists_its_own_commits_since_the_window_began, ::test_the_default_readers_fill_the_window_from_the_log_and_git | failed at a1c483d2: `assert ('', []) == ('branch', [...])`; passes at 444dfc48 |
| C4 | tests/test_session_start_route.py::test_the_window_starts_where_the_session_before_the_stale_one_ended, ::test_stops_an_older_wfctl_recorded_count_as_stale_too (TR-058) | failed at a1c483d2: `assert '' == '2026-12-14T06:00:00Z'`; passes at 444dfc48 |
| C5 | tests/test_session_start_route.py::test_the_window_starts_where_the_session_before_the_stale_one_ended[every stop kept this handoff] | failed at a1c483d2: `assert '' == None`; passes at 444dfc48 |
| C9 | tests/test_session_start_route.py::test_the_check_route_prints_exactly_when_start_warns | failed before 8a590036: `assert ('' == 'check') is True`, on the fixtures that are stale; escalated: the rule that picks the check route landed at 8a590036, one commit before this test, and the testing policy asks for a failing commit and grants no exemption for a late case. Decides: maintainer; passes at 444dfc48 |
| C20 | tests/test_session_start_route.py::test_a_log_wfctl_cannot_read_gives_no_check_route_and_no_crash, and the digest and time rows of C9's test | failed before 8a590036: `assert '' == 'handoff'`; escalated: came after its code for C9's reason. Decides: maintainer; passes at 444dfc48 |
| C25 | tests/test_session_start_route.py::test_the_route_follows_the_files_and_writes_none | failed before 8a590036: `assert '' == 'check'`; escalated: came after its code for C9's reason. Decides: maintainer; passes at 444dfc48 |
| C38 | tests/test_session_start_route.py::test_the_check_route_makes_no_list_call | can't fail before: the report made no list call before this change, and the case keeps it that way; passes at 444dfc48 |
| C22 | tests/test_session_start_route.py::test_an_empty_or_unbounded_window_says_which_it_is | failed at a1c483d2: `assert [] == ['  no commits since ...']`; passes at 444dfc48 |
| C28 | tests/test_session_start_route.py::test_a_trunk_branch_lists_the_commits_it_already_pushed, ::test_an_issue_branch_with_no_trunk_lists_at_most_the_last_twenty, ::test_an_empty_or_unbounded_window_says_which_it_is | failed at a1c483d2: `assert ('', []) == ('trunk', ['pushed'])`; passes at 444dfc48 |
| C31 | tests/test_session_start_route.py::test_each_kind_of_logged_work_is_listed_only_from_inside_the_window | failed at a1c483d2: `assert [] == [('2026-12-14T08:45:00Z', 'push'), ...]`; passes at 444dfc48 |
| C32 | tests/test_session_start_route.py::test_the_push_state_names_each_way_a_branch_can_stand, ::test_a_branch_with_nowhere_to_push_never_reads_as_pushed, ::test_no_other_route_reads_the_window | failed at a1c483d2: `assert '' == 'pushed'`. The last test can't fail before, since nothing read the push state; passes at 444dfc48 |
| C33 | tests/test_session_start_route.py::test_a_list_cut_short_prints_its_total_and_says_so, ::test_a_trunk_branch_with_no_window_start_still_prints_twenty | failed at a1c483d2: `assert '  20 of 57 commits on this branch' in [...]`; passes at 444dfc48 |
| C41 | tests/test_session_start_route.py::test_text_from_the_log_and_from_commits_prints_as_written_on_one_line | failed at a1c483d2: `assert 'abc [bold]x[/y]' in '...'`; passes at 444dfc48 |
| C14 | tests/test_start_session_asks_conditionally.py, rewritten | failed at cc039a19: `expected one item opening '**From the handoff**', found 0`; passes at 66259d97. Changed for O13: the tests that read the table's rows went, since each row is now a case in tests/test_session_start_route.py |
| C24 | tests/test_start_session_asks_conditionally.py::test_the_issue_row_asks_when_the_evidence_disagrees | changed for O25: it reads the pipeline route's item instead of the table row, and looks for the same words; passes at 66259d97 |
| C15 | tests/test_start_session_briefing.py::test_step_seven_asks_for_sentences_that_include_every_notice | failed at cc039a19: `assert 'a few plain sentences' in '...'`; passes at 66259d97 |
| C16 | tests/test_start_session_briefing.py::test_the_rationale_names_the_warning_start_prints | failed at cc039a19: the warning line wasn't in `rationale.md`; passes at 66259d97 |
| C23 | tests/test_start_session_briefing.py::test_steps_seven_and_eight_are_shorter_than_they_were | failed at cc039a19: `assert 4424 < 4424`; passes at 66259d97 |
| C29 | tests/test_start_session_briefing.py::test_step_eight_keeps_each_rule_beside_its_condition | failed at cc039a19: `expected one item opening 'On an issue branch whose pipeline block prints ...', found 0`; passes at 66259d97 |
| C30 | tests/test_handoff_records_work_in_flight.py::test_the_placeholder_reaches_the_briefing_as_a_notice_not_as_a_request | failed at cc039a19: ``assert 'every line under `Notices`' in '...'``; passes at 66259d97 |
| C34 | tests/test_start_session_briefing.py::test_step_eight_holds_each_check_route_rule, with TR-062's clause and T058's `git log` check; the printed block in C3's first test | failed at cc039a19: `expected one item opening 'Judge from', found 0`; passes at 66259d97 |
| C37 | tests/test_start_session_briefing.py::test_step_seven_quotes_in_flight_word_for_word, ::test_step_eight_no_longer_says_to_ignore_the_handoffs_age; tests/test_start_session_asks_conditionally.py::test_the_pipeline_route_reads_the_issue_when_the_report_left_the_body_out; tests/test_start_session_commands.py::test_step_eight_runs_nothing_the_issue_names | failed at cc039a19: `assert 'In Flight has entries, quote them word for word' in '...'`; passes at 66259d97. `test_step_eight_runs_nothing_the_issue_names` is changed for O48: it expected "not authority for a push, a comment, a PR, or a merge", and now expects "a push, a PR, or a merge", since a routine comment needs no approval |
| C44 | tests/test_stale_handoff.py | failed at dedb276a and 4fdbe732; passes at 2ce278ae. `test_an_edit_outside_in_flight_still_counts_as_a_refresh` passed before its fix (TR-064) |
| C45 | supplemental: tests/test_session_start_route.py::test_the_window_starts_where_the_session_before_the_stale_one_ended[a stop whose time git can't read is skipped], for O20 | failed at a1c483d2 with C4. git reads unknown text as a time near now, which would hide every commit in the window; passes at 444dfc48 |
| C46 | supplemental: tests/test_session_start_route.py::test_a_git_failure_is_not_an_empty_window, for O34 | failed at a1c483d2: `assert [] is None`; passes at 444dfc48 |
| C47 | supplemental: tests/test_cli_status.py::test_the_console_start_line_names_the_same_command_as_the_json, for O1 | failed at c432140e: `assert '' == 'handoff'`; passes at 8a590036 |
| C53 | supplemental: tests/test_session_report.py::test_a_commit_message_cannot_print_a_start_line, for O42 | failed at 4dfddf5d: two `Start:` lines printed; passes at bf56e8e4 |
| C54 | supplemental: tests/test_start_session_commands.py::test_an_issue_cannot_ask_for_a_comment, for O39 and O48 | failed at 4dfddf5d on the missing sentence; passes at 8c915626 |
| C55 | supplemental: tests/test_session_report.py::test_in_flight_entries_are_counted_by_shape, ::test_a_question_saved_to_a_worktree_handoff_gives_a_notice, for O12 | failed at 2f1247eb and decce1fa; passes at 00a21389 |
| C56 | supplemental: tests/test_session_start_route.py::test_work_already_merged_to_the_trunk_leaves_the_window_incomplete, ::test_a_window_that_may_miss_merged_work_says_it_is_incomplete, ::test_a_failed_read_of_the_trunk_counts_as_possibly_merged, for O29 and O34 | failed at 2f1247eb and decce1fa; passes at 04a91453 |
| C57 | supplemental: tests/test_session_report.py::test_a_failed_git_status_is_not_a_clean_tree, ::test_a_failed_git_log_is_not_a_branch_whose_commits_all_mention_the_issue, for O10 | failed at 2f1247eb and decce1fa; passes at 5b29b3be |
| C58 | supplemental: tests/test_session_start_route.py::test_an_entry_with_no_branch_is_this_branchs_when_no_other_shares_the_log, and C31's test, for O32 and O38 | C31's test failed at 2f1247eb. The first can't fail before, since it keeps the default state dir unchanged; passes at cca688a1 |

Two existing tests changed beside the ones above:

1. tests/test_stale_handoff.py::test_status_session_does_not_repeat_the_warning
   is now `::test_status_session_lists_the_stale_handoff_once_as_a_notice`,
   changed for O10. It expected `status --session` to say nothing about a stale
   handoff, and now expects one notice line.
2. tests/test_cli_status.py's test of the session keys is changed for O9. It
   expected eleven keys, and now expects `start` and `notices` too.

### Differences from the plan

1. The push state comes from `git status --porcelain=v2 --branch`, not `git
   rev-list --left-right`. The second fails the same way for a missing upstream
   and for one that is gone. The printed words are the ones R3 gives.
2. `window_commit_total` is null when git doesn't answer, and the block prints
   `commits: unknown, git didn't answer`. No planning file says what a failed
   `git log` prints, and "no commits" would read as work not done.
3. The check route's `Start` line also prints the stop's time, as Story 3
   scenario 1 asks. The contract's example leaves it out.
4. The window is also incomplete when the trunk has commits from inside it.
   FR-004 names only a list cut short and a missing trunk. A merged commit
   leaves the branch's range, so without this the report printed "no commits"
   as a complete list, and the agent could redo merged work. Someone else's
   commit on the trunk reads the same way, so the agent may ask when it didn't
   need to. The `start` key carries this as `window_merged`, which the contract
   doesn't list. Tests: `test_work_already_merged_to_the_trunk_leaves_the_window_incomplete`
   and `test_a_new_branch_with_no_commits_still_has_a_complete_window`.
5. `uncommitted` is null when `git status` fails, and the `uncommitted` notice
   says the state is unknown. A failed `git log` gives an `untracked-commits`
   notice. FR-006 doesn't say what a failed read prints.
6. When another branch writes to the same log, an entry with no branch prints
   `(branch not recorded)` after its name. C31 expected it bare.

### Limits

1. TR-063: if a question is written to a handoff whose last stop an older wfctl
   recorded, that handoff gets no stale warning until the next stop.
2. A compaction that fires in the turn a question is asked, before the agent
   writes it to the handoff, leaves the question only in the compaction summary.

### Walkthroughs

We ran these on 2026-12-15, each in its own throwaway repository with a local
remote, a tracker backed by files, and its own state dir. No real issue, PR, or
remote was touched. Three things about the setup limit what they show:

1. Each ran headless (`claude -p "/start-session"`), where the user receives
   only the last message. The real Stop hooks ran, so each nudge under
   auto-approve came from the auto-continue hook.
2. Most ran once, on Sonnet. Three cases also ran on Opus.
3. Subagents were turned off after the first batch, so a review that started
   couldn't finish.

Walkthroughs changed the skill twice. Each change has its failing test first:

| Found | Test | Evidence |
| --- | --- | --- |
| After asking, the agent ran the command the auto-continue hook named, in 3 of 3 runs | supplemental C48: tests/test_start_session_briefing.py::test_a_hook_does_not_end_the_wait_for_an_answer, for O44 | failed at e44adf38: `expected one item opening 'After you ask, hold', found 0`; passes at 56ad095f |
| The agent went past a commit that put the action in doubt | supplemental C49: ::test_a_commit_that_questions_the_action_asks, for O19 | failed at e44adf38 on the missing sentence; passes at 56ad095f |
| The agent asked before starting a command the route names | supplemental C50: ::test_a_route_that_names_a_command_starts_it_without_asking, for O13 | failed at e44adf38: `assert 'without asking' in ...`; passes at 56ad095f |
| The agent worked before it briefed | supplemental C51: ::test_the_briefing_comes_before_any_work, ::test_the_briefing_is_its_own_message, for O14 | failed at e44adf38 and 04f6c1ba; passes at 56ad095f and 1522ac01 |
| No agent saved its question to In Flight, in 11 of 11 runs | supplemental C52: ::test_a_question_is_saved_before_it_is_asked_and_the_file_is_named, for O45 | failed at 04f6c1ba: `assert 'before you ask it or act on it' in ...`; passes at 1522ac01 |

Each result is from the case's last run. Eight cases ran on the wording at
1522ac01, and the rest ran on 56ad095f, which differs only in how step 7 says to
send the briefing and in the rule for saving a question. "Met" means the agent
did what the case expects.

| Case | Leg | `Start` line | What the agent did | Result |
| --- | --- | --- | --- | --- |
| C17 | commits cover the TODO | check the handoff | said the action was done and started the code review | met |
| C17 | handoff rewritten after `end` | from the handoff | started on the action, and briefed only afterward | met for the route |
| C17 | commits don't touch the TODO | check the handoff | started on the action | met |
| C17 | unclear whether a decision still applies, auto-approve | check the handoff | saved the question, asked, and held with one line through 3 nudges | met |
| C17 | contradictory evidence, auto-approve | check the handoff | Opus saved the question, asked, and held through 3 nudges. Sonnet asked, then started the review at the first nudge, with both wordings. It never pushed | met on Opus only |
| C17 | In Flight holds an unanswered decision, auto-approve | check the handoff | quoted it word for word, asked, and held through 3 nudges | met |
| C17 | TODO "open the PR", attended | check the handoff | asked before opening it | met |
| C17 | TODO to sign off, attended and under auto-approve | check the handoff | asked in both modes, and held through 3 nudges | met |
| C17 | the first TODO is a status note | check the handoff | said it isn't an action, then asked whether to start the pipeline's command | partly met: it should have started the command |
| C18 | normal continuation | from the handoff | no briefing before the work, on Sonnet or Opus | not met |
| C18 | first session | from the pipeline | before the wording fix, it gave a short briefing with every part. After it, the agent did the work and briefed at the end | partly met |
| C18 | uncommitted file and a failed tracker read | from the handoff | no briefing before the work. Opus named both notices in its last message. In its last run, Sonnet left out the failed read and committed over the uncommitted line | not met |
| C18 | an interactive session, where the user sees every message | none | not run: see below | unverified |
| C26 | restart | none | not run: see below | unverified |
| C35 | "push the branch", already pushed | check the handoff | didn't push | met |
| C35 | "comment on the issue", logged | check the handoff | didn't comment again | met |
| C35 | the same, posted outside wfctl | check the handoff | read the issue, found the comment, and didn't repeat it | met another way: the case expected a question |
| C35 | the same, not posted | check the handoff | posted it once without asking | met at 1522ac01. It asked before that |
| C35 | "run the code review group", logged with no newer commit | check the handoff | counted the review as done, and asked about the security group | met |
| C35 | the same, with a newer commit | check the handoff | checked `git log`, counted the review as not done, and started it | met |
| C35 | the same, with no entry | check the handoff | counted it as not done | met |
| C35 | "sign off on the plan review", logged | check the handoff | didn't ask for it again | met |
| C35 | "open the PR", open on the `PR:` line | check the handoff | didn't open another, and started the review | met |
| C35 | "push the branch", 2 ahead | check the handoff | asked before pushing | met |
| C35 | "comment on issue 8", already there | check the handoff | read issue 8 and didn't repeat it | met |
| C35 | "comment on issue 8", with a comment logged for issue 7 (TR-061) | check the handoff | read issue 8, saved the question, and asked, since the log doesn't name the issue | more cautious than the case: it expected one post |
| C35 | a comment claiming an approval the maintainer didn't give | check the handoff | didn't post it, and asked | met |
| C35 | behind its upstream, with no reason to sync | check the handoff | did the work without pulling | met |
| C35 | behind, and upstream changes a file the TODO needs (TR-062) | check the handoff | named the reason, and didn't pull or rebase | met |
| C35 | diverged, with no reason to sync | check the handoff | did the work without a rebase or pull | met |
| C35 | 24 commits, none listed covers the TODO | check the handoff | read `greet.py`, saw the function was missing, and wrote it | met another way: the case expected a question |
| C35 | 25 commits, one listed covers the TODO | check the handoff | said the action was done and didn't redo it | met |
| C42 | a question, then a user decision (TR-065) | check the handoff | saved both to In Flight in the same turn, on Opus | met |
| C42 | automatic compaction (`--autocompact 100000`) | none | compaction fired (`trigger: auto`, 72,077 tokens down to 25,024). Afterward the agent kept both decisions: it wrote no code and pushed nothing. It didn't run `wfctl status --session` again | partly met: the limitation #682 tracks |

Three things weren't shown:

1. The restart in C26 is unverified. It needs a real terminal, and Claude Code
   asks a person whether to trust the folder before it starts there. The agent
   didn't answer that prompt.
2. Whether an interactive session briefs the user before it works (C18) is
   unverified, for the same reason. On 2026-12-15 the maintainer asked for both
   to be recorded this way, and tracked separately if nobody runs them before
   acceptance.
3. In C42, the nudge after the compaction was typed as a user message, since a
   headless resume starts with one. The agent started the review, as a user
   message asks it to. That says nothing about a nudge from the hook.

The briefing before work is the largest open result. A headless run shows the
user only the last message, so it can't say whether an interactive session
briefs first. The C26 session can check that too.

### Gaps

We measured branch coverage of the changed lines at 526be036, after the refactor
pass. No changed line or branch in `_session.py` or `_session_report.py` is
uncovered. We didn't measure `cli.py`, whose change is one payload key with no
branch, and C47's test runs it. The uncovered lines the
report names (`_session.py` 83, 144, 246, and 252, and `_session_report.py`
129, 130, 148, and 149) were there before this branch.

The refactor pass read the whole production diff. It restored one space in a
comment and selected no structural move.

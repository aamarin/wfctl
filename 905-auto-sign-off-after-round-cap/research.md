# Research: Auto-approve signs off once the round cap ends the review

## R1. Where the window is counted, and why the agent's file stays out of it

`start` (`wfctl/_review.py:1205`) reads `latest_sign_off(agent_dir)` for the person's sign-off and its round counts, and `_in_window` subtracts them from the rounds used. `rounds_in_window(agent_dir, group, rounds_dir)` (`_review.py:1492`) does the same for status. Neither reads any other file, so a separate `reviews/agent-sign-off.json` opens no window (`905-agent-sign-off-own-file.md`).

Decision: the agent check counts rounds with `rounds_in_window`, the same function status uses, so the agent check and status can't disagree about a group's count.

## R2. Reading the trunk's cap in CI

`trunk_rounds` (`_review.py:518`) takes no `trunk` and resolves the trunk through `trunk_refs(branch=branch)`. `check reviews` runs detached in CI and passes `--base`, which `trunk_refs` accepts as `trunk=`. So `trunk_rounds` and `_trunk_config` gain a keyword `trunk` passed straight to `trunk_refs`, and the recount reads the cap from the same ref `required_at` reads the groups from.

Rejected: reading the cap with `required_at`'s ref by hand in `check reviews`. That would be a second reader of `review.rounds` that the warning and default logic in `trunk_rounds` don't cover.

## R3. The recount in the notes reader

`coverage_from_notes` (`_review_notes.py:46`) walks the branch's own commits newest first. A new function, `counted_agent_sign_offs(repo_root, head, groups, cap, ...)`, walks them oldest first and keeps, for each commit carrying `signed off by auto-approve`:

1. The latest sign-off note of either kind on an older branch commit, which starts its window.
2. For each group, the distinct branch commits after that window start, up to and including the agent's commit, carrying `reviewed by <group>`.

The agent's commit counts when every group that owes commits at it, computed with `unreviewed` over the coverage without this agent tip, has at least `cap` noted commits in its window, and a first group, if any, has reviewed on the branch by `reviewed_on_branch`. `coverage_from_notes` appends the counted tips to its signed-off tuple, so every caller, `check reviews`, `review sign-off`, and `unlisted`, gets them, and `check reviews` calls the function again for its message.

A cap of 0 counts no agent sign-off, since the record's E4 says every change then needs a person.

Pinned details (plan review PR-007):

1. The cap: `coverage_from_notes` calls `_review.trunk_rounds(repo_root, timeout, branch=branch, trunk=trunk)` itself, only when the branch carries an agent line, so its four callers keep their signatures.
2. The window: a recount window starts at the newest older branch commit carrying `signed off by a person` or `signed off by auto-approve`. `signed off for <group> by a person` doesn't start one, since locally it opens no window either.
3. The owing set and the first-group test both run over the coverage with every agent tip removed, so the candidate can't make the first group read as reviewed.
4. The same function, `agent_sign_off_counts(repo_root, head, candidate, groups, cap, …)`, answers both CI and the local command (FR-020). Locally it reads the local notes with `candidate` as the tip that would carry the line, before anything is written. So a round tallied on another branch of the issue, or a completed round whose note `review check` withheld, fails locally first.

## R3a. `review sign-off` and the agent's tip (plan review PR-002)

`coverage_from_state(agent_dir, groups, agent=True)` takes a keyword that leaves the agent's tip out when False. `review sign-off` and its first-group form pass `agent=False`, so a person signing off on the agent's commit sees the commits as pending and writes `signed off by a person` there. Every other caller keeps the default and counts the agent's tip.

## R3b. Write order and repair (plan review PR-003)

The command writes `reviews/agent-sign-off.json` first, then the note, then sends. A rerun whose `--head` equals the file's `sha` and whose recorded `after` equals the current person's sign-off skips every check but the mode, the grant, and `_refuse_unprotected`, and only writes the missing note and sends, as `review sign-off`'s repair does. Any other rerun hits check 5.

## R4. Blocker markers

From the shipped rubrics, read on 2026-12-04:

- `code-review/SKILL.md:180` prints each finding as `SEVERITY file:Lline — …`, with `BLOCKER`, `WARNING`, or `NIT` first.
- `reviewing-security/SKILL.md:303` prints `* Severity: High` under each vulnerability.

A code blocker is a line whose first word after optional markdown decoration (`*`, `-`, `#`, `_`, `` ` ``, spaces, a table pipe) is `BLOCKER`, matched as `^[\s*_`#>|-]*BLOCKER\b`. A security finding is a line matching `^[\s*_`#>|-]*Severity\s*:`. The `Severity:` rule applies to the group named `security`, whatever its skill, and to any group whose skill is `reviewing-security` (plan review PR-004). The `BLOCKER` rule applies to every group, since a custom rubric that writes `BLOCKER` means the same thing, and one that doesn't is accepted in the record (E15).

The reports read are those of the latest completed run in the window since the latest person's sign-off, for every required group, owing or not (plan review PR-001). An unfixed finding is exactly the case where a group owes nothing, since a fix commit would make it owe again. An owing group whose latest run has no `completed_at` is refused under its own check (spec Clarifications).

## R4a. The unprotected-host refusal (plan review PR-005)

The command calls `_refuse_unprotected("wfctl review agent-sign-off")` first, as `arch agent-accept` does, so a repository missing the `ask` rule for `wfctl auto-approve on` can't have the agent grant itself the mode and then end its own review.

## R4b. `review start` at the cap (plan review PR-009)

`review start`'s `RoundCapReached` handler reads the mode and grant. With both, it prints `Auto-approve is on: file the unfixed findings, then run wfctl review agent-sign-off --head <tip>.` instead of asking the user, and the existing line otherwise.

## R5. The guard leaves the new command alone

`_PersonCommand.of("review", "sign-off", …)` (`_review_gate.py:1202`) builds its word patterns with `(?<![\w-])sign-off(?![\w-])`, so `agent-sign-off` doesn't match, the same way `arch agent-accept` already passes. C18 pins it for this command.

## R6. Mode and grant

`wfctl.evidence.auto_approve(agent_dir)` and `newest_is_grant(agent_dir)` are what `_refuse_without_grant` (`cli.py:3586`) reads for agent-accept. The new command reads the same two, from `cli.py`, since `_review` mustn't import the evidence package's CLI-side helpers.

## R7. check-body

`_agent_accept_findings` (`cli.py:9385`) is the pattern: a body that doesn't carry the slug standing alone is a finding. The new `_agent_sign_off_findings(body)` reads `reviews/agent-sign-off.json`, and when its commit is on the branch up to HEAD, requires the first seven hex digits of the commit to stand alone in the body.

## R8. Filing a finding

`wfctl issue create --title T --body TEXT` is the tracker verb. The skill tells the agent to fill the body from the repository's issue template under `.github/ISSUE_TEMPLATE/` when there is one, and to link the issue number in the disposition table's row.

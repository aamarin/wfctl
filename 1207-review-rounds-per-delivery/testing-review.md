# Testing review: Review rounds per delivery

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 9747fd594240c4f67b040e457ebd1f5f085fe942 | test plan |
| design.md | 0e312245b46e283081a3d7ff4a648d72f6baabaa | design |
| spec.md | d4c84422b88e35c93d092e89f4aed81dc860913b | requirements |
| plan.md | 4ed2e6f3eef00b119a8621b769b208cb13b18513 | implementation plan |
| research.md | 5409aa139b0c40e4e5b1db034972ddba0af8b6f7 | research |
| data-model.md | d55051ec7e38ef17418903d5e3c9d9ae56e1670a | data model |
| quickstart.md | 4de73160a6de64c4c751d92ba502fcad7245a4c6 | validation steps |
| contracts/cli.md | ccabdef2cd1c0262cbe9234e67bcf3afce7e7ce8 | command contract |
| contracts/review-notes.md | 7dcc2105156ee4de8f765c322e012c6c865bcd50 | note contract |
| docs/architecture/delivery-rounds-follow-branch.md | 891dd625a8d8e10846e70896c404903cfdc5c8bc | architecture record |
| docs/architecture/review-round-window.md | 467c830e281b97a95ac3269a7710961f964b97f1 | architecture record |
| docs/architecture/agent-signs-off-at-round-cap.md | 225b04ad885d30b2899b4dc8dc51a191a11ea6c7 | architecture record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/design/1207-delivery-records-start-counts.md | c0ce83633870d2660ed8b323d887b729250aaf0d | design record |
| docs/architecture/design/1207-note-lines-name-issue.md | 7fa64b03a17b32e7e2f1a0a443e0b6eceba09459 | design record |
| docs/architecture/design/1207-earlier-names-from-reflog.md | 47be418cd9922edb196cf4bb10e4603137e7bc58 | design record |
| docs/architecture/first-review-group-sign-off.md | c049e1c1a0f0289b446eacf0bd9ce1a7fa9441a5 | architecture record |
| issue #1207 | fa91103721029d814b5b4ccbbd7ffd8c3d802610 | issue |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 0ae44017952a5f7b6eaf2545c011c7ecfa8fbd85
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- Summary: The terminal confirmation has no obligation or case.
- About: O10, C13
- Evidence (round 1): test-plan.md § Obligations O10 covers only "Without a prompt or a terminal", and O14 cites only FR-012 and E7. contracts/cli.md § Approval says "At a terminal, the command asks the person to type the delivery number, and anything else writes nothing." FR-010 makes the terminal one of the two approvals.
- Why it matters: a command that accepts any typed answer, or never asks at a terminal, passes every case, and the approval is then missing on every host without a prompt.
- Response: fixed by O40 and C49, which run both authorize commands at a terminal with the right number, a wrong one, and an empty answer.

### TR-002 · BLOCKER · fixed

- Summary: The measurement cases leave out the delivery, the added rounds, and the time.
- About: O26, C33
- Evidence (round 1): test-plan.md § Obligations O26 says "lists each authorization once with its reason", and C33 checks only the reason. FR-025 says `wfctl measure` MUST report "its delivery, added rounds, reason, and time". C32 checks the event, not the measurement.
- Why it matters: a measurement that drops the delivery, the rounds, or the time passes every case while FR-025 fails.
- Response: fixed by O26, which names all four fields, and C33, which checks each field of one opening and one addition and that each appears once.

### TR-003 · BLOCKER · fixed

- Summary: A stacked branch's sign-off line can hide added rounds, and C41 doesn't try it.
- About: O34, C41
- Evidence (round 1): test-plan.md § Obligations O34 says the lower branch "can only make the check refuse", and C41 stacks a delivery 1 branch on a delivery 2 branch only. contracts/review-notes.md § Reading, rule 2, applies only additions "numbered above every `sign-off follows` line", the lines name no issue, and each issue numbers its own authorizations. If the lower branch carries `sign-off follows authorization 3` and the upper issue adds 2 rounds as authorization 1, with both in delivery 1, the limit is 4 instead of 6.
- Why it matters: the check would then count the agent's sign-off at 4 of 6, which E6 says it must refuse. C41 would pass and O34 would be false.
- Response: fixed by the issue key on every new note line (`1207-note-lines-name-issue.md`, contracts/review-notes.md § Reading) and by C41, which tries this pair at 4 of 6. TR-013 covers a narrower gap in the same case.

### TR-004 · BLOCKER · fixed

- Summary: No source says whether a first group's own sign-off ends the added rounds.
- About: O9, O38, O39, C46, C48
- Evidence (round 1): test-plan.md § Obligations O9 says "A sign-off" ends the added rounds, O38 says "A sign-off notes the authorization it follows", and O39 offers the first group its own sign-off. FR-009 says "the branch's next sign-off by a person" and names no kind. review-round-window.md ends added rounds because a sign-off gives every group the cap again, and AGENTS.md says a first group's sign-off "gives no group more rounds".
- Why it matters: if `wfctl review sign-off --group <name>` ends them, the other groups lose rounds the maintainer just added. If it doesn't, the note line must not be written for it. Either behavior passes every case.
- Response: fixed by the maintainer's answer of 2026-12-15 in spec.md § Clarifications, FR-009, and FR-014. The added rounds stay. O47 and C57 check it in `review start` and in the recount.
- Decides: maintainer

### TR-005 · MAJOR · fixed

- Summary: Nothing shows that an authorization doesn't allow a second agent sign-off.
- About: O22, C28
- Evidence (round 1): test-plan.md § Obligations O22 covers one agent sign-off at 4 of 6 and at 6 of 6. review-round-window.md § Consequences says "Adding rounds doesn't let the agent sign off a second time under auto-approve", and it signs off "at most once between a person's sign-offs".
- Why it matters: code that treats an authorization as a fresh start would let the agent sign off twice, and no case tries it.
- Response: fixed by FR-027, O41, and C50, which try a second agent sign-off after added rounds and after a new delivery, in the command and in the recount.

### TR-006 · MAJOR · fixed

- Summary: Counting with WFCTL_STATE_DIR set, or with no issue in the branch name, has no case.
- About: O14, C17, P6
- Evidence (round 1): test-plan.md § Obligations O14 and § Failure families P6 cover only the authorize refusals. spec.md § Edge Cases says that with `WFCTL_STATE_DIR` set, "rounds are counted as they are today", and data-model.md says such a branch "reads none of these files".
- Why it matters: a `review start` that reads another issue's `deliveries.json` from a shared folder would use the wrong limit. Existing tests may run in such a folder, but none of them holds a delivery record.
- Response: fixed by O46 and C56, which put another issue's record in the shared folder and repeat the check on a branch with no issue.

### TR-007 · MAJOR · fixed

- Summary: Two authorizations at once have no case.
- About: O28, C35, O21
- Evidence (round 1): test-plan.md § Cases C35 runs "concurrent starts, and a start while a delivery opens", and C25 adds rounds one after the other. research.md R-003 takes the lock only "after the person confirms", FR-001 keeps exactly one delivery open, and FR-019 gives each authorization its own number.
- Why it matters: the state can change while a person is confirming. Code that checks before the prompt and not again under the lock could open a delivery twice, add rounds to a closed one, or give two authorizations one number.
- Response: fixed by O49 and C59, and by research.md R-003, which now runs the refusals again under the lock.

### TR-008 · MAJOR · fixed

- Summary: C20 tries wrong types but not values that break the record's rules.
- About: O17, C20, P3, P10
- Evidence (round 1): test-plan.md § Cases C20 says "delete the record, corrupt it, give it wrong types, and lower the tally". data-model.md says "Anything that breaks a rule makes the record unreadable", and its rules include numbers that count up with no gap and added rounds of 1 or more.
- Why it matters: a record with a gap in its numbers, or with 0 or negative rounds, has the right types and could be counted.
- Response: fixed by C20, which breaks each rule in the data-model.md table and runs every command O17 names.

### TR-009 · MAJOR · fixed

- Summary: The crash risk plan.md names has no obligation.
- About: O17, O2
- Evidence (round 1): test-plan.md § Obligations has no row for it. plan.md § Risks lists "A crash between writing the record and the round" and says "A record with no round is valid, and the reverse would refuse". C1 and C3 show only starts that finish.
- Why it matters: code that writes the round first passes every case, and a crash then blocks the issue with a lost-record error.
- Response: fixed by O42 and C51, which stop a first start between the two writes.

### TR-010 · MAJOR · fixed

- Summary: The constraint that an older wfctl can read every changed file has no obligation.
- About: O20, O35, C23, C42
- Evidence (round 1): test-plan.md § Cases C42 reads an older file with the new code, the opposite direction, and C23 shows only the note lines. plan.md § Constraints says "An older wfctl has to read every changed file and note without failing" and that `run.json` doesn't change.
- Why it matters: a change to the tally folder names, the existing `sign-off.json` fields, or `run.json` would break an older wfctl or #1182, and existing tests show this only in passing.
- Response: fixed by O43 and C52, which check the folder names, the `sign-off.json` fields, and the `run.json` fields.

### TR-011 · MINOR · fixed

- Summary: The test C7 names checks only the exit code.
- About: O5, C7
- Evidence (round 1): test-plan.md § Cases C7 names test_a_second_branch_on_the_same_issue_shares_the_count, whose only assertion is `result.exit_code == 1`.
- Why it matters: this change adds other refusals that exit 1, such as a lost record, so the test could pass for the wrong reason.
- Response: fixed by C7, which now changes the test to check the cap message too.

### TR-012 · MINOR · fixed

- Summary: The completion criteria leave out checks the spec requires.
- About: Completion criteria
- Evidence (round 1): test-plan.md § Completion criteria names `wfctl verify`, the walkthrough, and the untried prompt. spec.md § Validation Strategy also requires `uv run wfctl doctor` and the `wfctl measure` figures in the PR.
- Why it matters: the plan can read as complete with those two not run.
- Response: fixed by § Completion criteria, which now lists `uv run wfctl doctor` and the `wfctl measure` figures.

### TR-013 · BLOCKER · fixed

- Summary: No case shows that the lower issue's rounds don't count on a stacked branch.
- About: O34, C41
- Evidence (round 2): test-plan.md § Obligations O34 says the check "uses only the lines of the issue the agent's sign-off names". C41 tries a lower sign-off and a delivery 1 branch on a delivery 2 branch, and it never says the lower issue has completed rounds or that they don't count. 1207-note-lines-name-issue.md § Consequences says "A round that names another issue doesn't count." contracts/review-notes.md § Reading can be read the other way. The check "reads only the new lines that name that issue", and rule 4 then counts a commit in delivery 1 with `reviewed by <group>` "and no delivery line for that group". A lower issue's round has both lines, so once its own line is ignored, it looks like an old round.
- Why it matters: code that follows rule 4 literally counts the lower issue's rounds for the upper one. With 3 rounds on the lower branch and 1 on the upper, the check accepts the agent's sign-off at 1 of 4, which FR-020 and E6 say it must refuse. Every case would pass.
- Response: fixed by the last stack in C41, where the check refuses at 1 of 4 with 3 rounds on the lower branch, and by O34. Rule 4 in contracts/review-notes.md § Reading now says a delivery line from any issue keeps the commit from counting as an old round.

### TR-014 · MAJOR · fixed

- Summary: No case shows that old rounds stay out of delivery 2 in the recount.
- About: O20, C24, C21
- Evidence (round 2): test-plan.md § Cases C24 recounts "notes with no delivery line" and expects today's answer, so it covers delivery 1 only. C21 doesn't say that any round lacks a delivery line. FR-022 says the check MUST read such a round as delivery 1.
- Why it matters: an issue reviewed before this change can open delivery 2 on the same branch. Code that counts a round with no delivery line in every delivery would accept the agent's sign-off with no round in delivery 2, and C24 would pass.
- Response: fixed by C24, where the check refuses the agent's sign-off with 4 old rounds and delivery 2 open.

### TR-015 · MAJOR · fixed

- Summary: A failed write during the agent's sign-off has no case.
- About: O38, C47, C36
- Evidence (round 2): test-plan.md § Cases C47 reads the notes after an agent sign-off that works, and C36 fails only an authorization's own note. contracts/review-notes.md § Writing, rule 4, says "If any of them fails, it writes none after it."
- Why it matters: if an added-rounds line fails and `signed off by auto-approve` is still written, GitHub uses a limit that's too low and can count a sign-off it should refuse.
- Response: fixed by O38 and C62, which fail each of the agent's note writes in turn. C65 does the same for a person's sign-off.

### TR-016 · MAJOR · fixed

- Summary: C60 doesn't check the number a sign-off writes to the notes.
- About: O50, C60
- Evidence (round 2): test-plan.md § Cases C60 adds rounds during a person's sign-off prompt and doesn't name the recount. O50 cites only research.md R-003. data-model.md § Sign-off says the number is "read with the round counts before the prompt", and contracts/review-notes.md writes it as `sign-off follows authorization <a>`.
- Why it matters: code can store the right number in `sign-off.json` and write the newest one in the note. The local limit is then 6 and GitHub's is 4, which FR-016 and FR-020 don't allow.
- Response: fixed by C60, which recounts from the notes the sign-off wrote and compares that limit with the local one.

### TR-017 · MAJOR · fixed

- Summary: A sign-off count above the current count has no case once a delivery is open.
- About: O16, C19
- Evidence (round 2): test-plan.md § Cases C19 covers a sign-off "before and after the delivery opened". data-model.md § A group's standing says "A sign-off count above `count` still counts every round since the delivery started", and no case tries it.
- Why it matters: `used` is `count` minus the larger start, so it goes negative without this rule, and the group gets extra rounds. For example, a delivery starts at 8, the sign-off records 12, and the tally drops to 10. The lost-count refusal doesn't apply, since 10 is above 8.
- Response: fixed by the new row in C19, with a start of 8, a sign-off at 12, a tally of 10, and 2 rounds used.

### TR-018 · MAJOR · fixed

- Summary: A person's sign-off with a missing or broken delivery record has no case.
- About: O17, O24, C20, C44
- Evidence (round 2): test-plan.md § Obligations O17 lists `review start`, both authorize commands, the agent's sign-off, and status, and leaves out `wfctl review sign-off`. C30, C31, and C44 don't break the record. The sign-off now reads the latest authorization number from it (data-model.md § Sign-off), and FR-023 says a sign-off MUST cover commits as it does today.
- Why it matters: a sign-off that crashes or refuses on a broken record leaves the maintainer no way to accept the commits, and every case passes.
- Response: fixed by O51 and C63. data-model.md § Sign-off now says the sign-off covers the commits, leaves the number out, and warns.

### TR-019 · MAJOR · fixed

- Summary: P10 covers only one of the three new files.
- About: P10, C20
- Evidence (round 2): test-plan.md § Failure families P10 names C20, which breaks only `deliveries.json`. data-model.md adds `round.json` and `delivery.json`, and C55 tries a missing `delivery.json`, not a malformed one.
- Why it matters: `review start` and `review check` read these two files, so an empty or malformed one can crash them. A broken `round.json` can also hide that a round named a delivery, which is how FR-015 detects a lost record.
- Response: fixed by O52 and C64, which P10 now lists. data-model.md § Round and § Run say how each broken file is read.

### TR-020 · MAJOR · fixed

- Summary: The walkthrough leaves out parts of what O27 promises.
- About: O27, C34
- Evidence (round 2): test-plan.md § Obligations O27 covers "review skill, reference, and threat model", and C34 follows only the review skill. plan.md also changes `opening-a-change`, and quickstart.md step 4 follows both skills. testing-policy.md says the author exercises what changed under `wfctl/agents/`.
- Why it matters: `opening-a-change`, docs/reference.md, or `THREAT_MODEL.md` could name a wrong command or keep the old rule, and the walkthrough would still pass.
- Response: fixed by C34, which follows both skills, runs each command as the three docs give it, and checks T21.

### TR-021 · MAJOR · fixed

- Summary: No case shows that opening a delivery leaves the agent's sign-off refused after a rename.
- About: O58, C73, C71
- Evidence (round 3): test-plan.md § Cases C73 lifts the refusal only when "a person signs off", and C71 checks a new delivery only for the rounds used. FR-029 refuses "while the branch has a run under an earlier name that no person's sign-off followed", and FR-027 says an authorization MUST NOT hide a blocker. data-model.md § A group's standing uses two different rules. The rounds used subtract what the delivery or the sign-off recorded, and the agent's check subtracts only what the sign-off recorded.
- Why it matters: code that uses one earlier-run count for both passes every case. After a rename that leaves a blocker behind, opening delivery 2 would then let the agent sign off over it. C53 opens a delivery after a blocker, but with no rename.
- Response: fixed by C73, which opens delivery 2 from the renamed branch, uses its rounds, and separately signs off on only the first group. The agent's sign-off is still refused after each.

### TR-022 · MAJOR · fixed

- Summary: No case renames a branch that ran its rounds under a name with no issue.
- About: O55, O56, C67, C69, C72
- Evidence (round 3): test-plan.md § Cases C67 to C70 start from a branch that names an issue, and C72 renames to a name with no issue. 1207-earlier-names-from-reflog.md § Decision counts the runs under each earlier name "that names a different issue or none". FR-005 says a rename MUST NOT lower a count.
- Why it matters: code that skips an earlier name with no issue passes every case. For example, `scratch` in the main checkout uses 4 of 4 rounds, is renamed to `983-new-name`, and starts at round 1.
- Response: fixed by C72, which uses 4 of 4 as `scratch`, renames it to `983-new-name`, and expects the next start to be refused. TR-026 covers a rename between two names with no issue.

### TR-023 · MAJOR · fixed

- Summary: C76 doesn't run the agent's sign-off when the reflog read fails.
- About: O62, C76, P2
- Evidence (round 3): test-plan.md § Cases C76 runs "`review start` and status". plan.md § Performance Goals says the agent's sign-off reads the reflog too, and 1207-earlier-names-from-reflog.md § Decision says "If git can't read the reflog, the review is refused". FR-029 makes that read the only thing that stops the agent after a rename.
- Why it matters: code that reads a failed read as no earlier names would let the agent sign off over an earlier blocker, and C76 would pass. A rename within one issue shows it most clearly, since the issue's tally already has the group at the cap.
- Response: fixed by O62 and C76, which run `wfctl review agent-sign-off` with the reflog read failing and expect it to refuse and write nothing.

### TR-024 · MAJOR · fixed

- Summary: No case opens a later delivery from another branch after a renamed branch opened its own.
- About: O57, C71
- Evidence (round 3): test-plan.md § Cases C71 tries "a delivery opened here, and one opened from another branch" as separate rows. FR-028 counts the earlier rounds "until a person signs off there for every group or opens a delivery from it". data-model.md § A group's standing subtracts only what "the open delivery and the sign-off recorded", and a delivery 3 opened from another branch doesn't record this branch's earlier names.
- Why it matters: code written from data-model.md brings the ended rounds back. A renamed branch at 4 of 4 opens delivery 2 and is at 0 of 4. Once another branch opens delivery 3, the renamed branch is at 4 of 4 again, so it can't use the new delivery.
- Response: fixed by C71, which opens delivery 3 from another branch and expects the renamed branch at 0 of 4. data-model.md § A group's standing now counts every delivery this branch opened, not only the open one. TR-027 and TR-028 cover narrower gaps in that new rule.

### TR-025 · MAJOR · fixed

- Summary: No case checks the cap message's count for this branch after a rename.
- About: O19, O60, C6, C22, C67
- Evidence (round 3): test-plan.md § Cases C67 checks that "the message gives the earlier name", C22 uses two branches, and § Assumptions says C6's text changes without saying to what. FR-017 counts the rounds that "ran on this branch, including under an earlier name". research.md R-004 counts only the `round.json` files that name this branch, and a rename leaves the old name in them.
- Why it matters: code written from R-004 says "0 of them ran on this branch" after a rename within one issue, when all 4 did. The maintainer reads that number to choose between more rounds and a new delivery.
- Response: fixed by C6 and C67, which each expect the message to say that all 4 rounds ran on this branch, and by research.md R-004, which now counts the files that name an earlier name.

### TR-026 · MAJOR · open

- Summary: No case renames a branch from one name with no issue to another.
- About: O55, C72, C67
- Evidence: test-plan.md § Cases C72 renames an issue's branch to a name with no issue, and `scratch` to `983-new-name`. It never renames `scratch` to another name with no issue. The sources also word the rule differently. data-model.md § A group's standing counts the runs under each earlier name "whose issue differs". 1207-earlier-names-from-reflog.md § Decision counts them under each name "that names a different issue or none". FR-005 says a rename MUST NOT lower a count.
- Why it matters: when neither name has an issue, the two issues don't differ, so code written from data-model.md skips the earlier runs. Such a branch keeps its count in a folder named after the branch, so no issue tally holds the rounds either. In the `main` checkout, `scratch` at 4 of 4 is renamed to `scratch-2` and starts at round 1. Every case passes.
- Response: add that rename to C72, with the next start refused at 4 of 4. data-model.md should also use the design record's wording.

### TR-027 · MAJOR · open

- Summary: No case renames a branch again after it opened a delivery.
- About: O57, C71, C69
- Evidence: test-plan.md § Cases C71 opens a delivery from the renamed branch and never renames it again, and C69 renames twice with no delivery. data-model.md § A group's standing says a delivery counts as opened by this branch "when its `branch` is the current name, or a name this branch was renamed from".
- Why it matters: code that compares only the current name passes every case. For example, a branch at 4 of 4 is renamed to `983-new-name` and opens delivery 2, so it's at 0 of 4. A second rename to `983-newer-name` puts it back at 4 of 4, and FR-028 says opening the delivery ended those rounds.
- Response: add that second rename to C71, within the same issue, with the branch still at 0 of 4.

### TR-028 · MAJOR · open

- Summary: The copy case doesn't show that a delivery opened by the branch it was copied from doesn't count.
- About: O57, C71
- Evidence: test-plan.md § Cases C71 says "copy one branch twice and open a delivery from one copy, and the other copy keeps its 4 rounds". data-model.md § A group's standing says "A name it was copied from doesn't count". In C71, neither copy was copied from the other, so the name that opened the delivery isn't among the other copy's earlier names.
- Why it matters: code that treats a copied name like a renamed one passes C71 and gives used rounds back. For example, `626-old` at 4 of 4 is renamed to `983-a`, and `983-a` is copied to `983-b`. When `983-a` opens delivery 2, `983-b` should stay at 4 of 4, and that code puts it at 0 of 4. I checked in a scratch repository that the copy's reflog holds both the rename and the copy.
- Response: add that sequence to C71, with `983-b` still at 4 of 4.

### TR-029 · MINOR · open

- Summary: C76 runs only one of the two authorize commands.
- About: O62, C76
- Evidence: test-plan.md § Cases C76 names only `wfctl review authorize delivery`. O62 says "the authorize commands", and data-model.md § A group's standing says "both authorize commands". The refusal table in contracts/cli.md has no row for a failed reflog read.
- Why it matters: `wfctl review authorize rounds` could skip this refusal with no case failing. The harm is small, since a person approves the command and `review start` still refuses.
- Response: name both commands in C76.

## Disagreements

- O4, O5, and O24 read `planned`, while C6, C7, C30, and C31 name existing tests.
  Each row still has new cases to write, so `planned` fits. All four tests exist.
  C6, C30, and C31 show their outcomes, and C7 does once its message check is added.
- spec.md § Validation Strategy asks for a try of Claude Code's prompt, and the plan
  leaves it to the maintainer once the tool is reinstalled. plan.md § Risks and
  quickstart.md say the same, and the PR has to disclose it, so this isn't a finding.
- C75 names an existing test, and it shows the outcome. Its expected text, `run 001 · round 1 of 4`,
  has to change because contracts/cli.md adds the delivery to that line. The test fails until it's
  updated, so this isn't a finding.
- C73 checks status under auto-approve and not the `review start` refusal, which contracts/cli.md says
  asks for the user too. The agent's sign-off still refuses there and names the person, so this isn't a
  finding.
- C6 and C7 leave "Fails before" empty, and each now checks a new cap message. That check fails until the
  message changes, and § Assumptions says C22 covers the change, so this isn't a finding.
- No case checks the cap message for rounds run before this change on a branch that was then renamed within
  one issue. C22 covers those rounds and C6 covers the rename, each alone. The refusal holds either way, so
  this isn't a finding.

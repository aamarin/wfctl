# Testing review: Acceptance-driven scope

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 1edafd5810097a4fc3b2ea4b162b7931195f3267 | test plan |
| design.md | afc0e557e6bd397eeeaf5dcafa8df133f7b7513f | design |
| spec.md | e4afe14ef8b07eb123bfc9d081e59e578fd8def0 | requirements |
| plan.md | d3f3f5f05241bd43e884629e0e79da5ddb31607f | plan |
| research.md | bc15b25b4805fe9261b6bf6e8f12008c1bbac893 | research |
| data-model.md | 1dd7c44bf384a459dfa26656fb3bd489d9d694dd | data model |
| quickstart.md | 4879750ebc38e673e1cb9748f5a3ad103829ebee | walkthrough steps |
| contracts/scope-command.md | 30fdcdcb9982049b88eb217bc441e51bbb430dcb | contract |
| contracts/readers-and-callers.md | a21831f1530b0eaa3d43187afcb6faff8228c7fa | contract |
| evidence/delivery-convergence.md | 8141698d08d51a212f6927bec736182584934691 | retrospective evidence |
| evidence/conditional-acceptance.md | 3e4f3947f4e95e13528547d05353911e16b6e5d7 | evidence FR-040 cites, not in the plan's `Inputs` |
| issue #1183 | d0c03fecbc126bcb268bbd74a4dcab15f967da1e | issue |
| docs/architecture/agreed-scope-kept-with-specs.md | 9cb84af7745b5e52e818fe8c8731360fea81a263 | design record |
| docs/architecture/design/1183-agreed-text-apart-from-changes.md | 60ccc5f314ab58119cecc0cec84333b5ee91c60a | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of f9cda6819534c86d5024dabfdf703b8840464817
- Context: fresh
- Rubric: the parts TR-052 to TR-060 cite, and the cross-references of the rows edited to answer them
- Limited to: whether the edits that answer TR-052 to TR-060 close them, and whether those edits added a contradiction or a broken reference. The maintainer authorized this limit on 2026-12-17. This isn't a review of the whole plan, and the reviewer didn't look for gaps elsewhere. TR-001 to TR-051 are carried forward without a new check. The `1175-conditional-acceptance` folder was read in full. The findings skill was read as it stands today, before FR-014's added rules, FR-040, and FR-041 are written into it, so their absence isn't a finding. C26 and C81 haven't run on the new text.

## Findings

### TR-001 · BLOCKER · fixed

- About: O10, O13, O14
- Evidence, from the earlier plan: spec.md US1 scenario 3 says that with auto-approve on, "the agent still asks" when the issue gains a requirement. FR-014's last row says "Asked, even under auto-approve", and the issue has the same criterion. test-plan.md § Obligations and § Cases never mention auto-approve. C23, C25, and C26 don't say which mode they run in.
- Why it matters: Every walkthrough could run with auto-approve off and pass, while an unattended agent adds a requirement by itself. That is the scope expansion the issue exists to stop.
- Response: fixed by O33, with C23 and C26 both run with auto-approve on.

### TR-002 · BLOCKER · fixed

- About: O1, O18, O19
- Evidence, from the earlier plan: spec.md US1 scenario 1 says the issue is saved when the "test plan is first written", and FR-020 says a new test plan "MUST list the saved scope as its input in place of the live issue". test-plan.md § Obligations has no row for either. O1 and C1 show only what the command saves. O18 cites FR-020, but C13 and C16 compare the saved file's hash and never read a plan. C12 looks for the scope check, not for `wfctl scope save`.
- Why it matters: `/test-planning` could never save the scope, or could still list the live issue, and every automated case would pass. With no saved scope there is nothing to compare. With the live issue still listed, a typo fix makes a reviewed plan stale.
- Response: fixed by O32. C44 checks that the skill runs the save and that the contract lists `agreed-scope.md`, and C45 runs `/test-planning` with no saved scope.

### TR-003 · BLOCKER · fixed

- About: O13, O26
- Evidence, from the earlier plan: spec.md US1 scenario 5 says that after a declined edit "the saved scope is unchanged", and FR-013 says only an amendment changes it. test-plan.md § Cases C22 checks that "a declined edit passes the next check, and a later edit is reported". C13 checks the unchanged hash for an editorial outcome only, and O26 leaves the unchanged scope out.
- Why it matters: If `record declined` wrote the live text over the saved scope, the next check would report a match and a later edit would still be reported. C22 would pass, and the requirement the maintainer kept out would be in the agreed scope.
- Response: fixed by C22, which now checks that `agreed-scope.md` is unchanged and that the state is settled, not a match. O13 lists C22.

### TR-004 · BLOCKER · fixed

- About: O9, O21, P7
- Evidence, from the earlier plan: testing-policy.md § Rules says a change under `wfctl/agents/` is installed and the author "exercises what changed". spec.md § Validation Strategy says each edited skill is used in a live session "on a case where something has to be decided". test-plan.md § Policy repeats the rule, but no case in § Cases names `/speckit.analyze`, `/speckit.implement`, `/test-planning`, or `/pre-open`, which contracts/readers-and-callers.md lists as edited. C23 doesn't say which step it runs, and § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Why it matters: Analyze or implement could name the check without running it before the affected work, and only C12 would look. SC-001 also needs the agent to ask before any reviewer starts, and the issue asks for detection during a review. An unnamed step shows neither.
- Response: fixed by C23, C26, C28, C29, C38, C39, and C45, which name the steps they run, and by O37. C23 checks that no reviewer starts before the question. TR-019 covered the narrower gap that was left.

### TR-005 · MAJOR · fixed

- About: O14, O15, C26
- Evidence, from the earlier plan: spec.md FR-015 and US3 scenario 3 say that filing an issue doesn't close a required security or correctness fix. SC-003 says each row names "the requirement or consequence, the evidence, and who decides". test-plan.md § Obligations O14 keeps only the outcome and the severity rule. § Cases C26 is "one finding of each kind in FR-014", which doesn't set up O15's fix to an accept or refuse rule.
- Why it matters: An agent could defer a required security fix to an issue, or give the right outcome with no evidence or authority, and C26 would pass. O15 would have no evidence unless one of the findings happened to change such a rule.
- Response: fixed by O14, which now holds SC-003's fields and FR-015's rule, by C26's required security fix with a follow-up issue ready, and by C41 for O15.

### TR-006 · MAJOR · fixed

- About: O16, C27, C28
- Evidence, from the earlier plan: spec.md FR-017 says a clean review, a passing check, or a used-up budget "MUST NOT count as that evidence". FR-019 asks for why the delivery is enough, "what stays open, and what would justify more work". test-plan.md § Obligations O16 says only that "the agent stops and says why", and C27 runs only with all evidence in place. C28 has an unmet criterion, but doesn't say that the checks and reviews passed.
- Why it matters: An agent that stops because the review came back clean would pass C27. So would one that never says what would justify more work.
- Response: fixed by O16, which now holds FR-019's three parts, and by C42, where every check passes and one criterion has no evidence.

### TR-007 · MAJOR · fixed

- About: O13, C23
- Evidence, from the earlier plan: spec.md FR-013 says that after an amendment the agent "reruns only those that existing rules require, and keeps the rest". test-plan.md § Obligations O13 says "the agent lists what it affects", and C23 stops at the list.
- Why it matters: An agent that reruns every review after an amendment, or reruns none, would pass C23.
- Response: fixed by O13's rerun half and C23, which continues past the list and checks that an unrelated reviewed file is left alone.

### TR-008 · MAJOR · fixed

- About: P5, C28, O17
- Evidence, from the earlier plan: test-plan.md § Failure families P5 says an agent can record an amendment nobody made, "and C28 shows it to the maintainer". C28 is "one unmet criterion and one editorial edit", with no amendment. plan.md § Risks says "The PR body shows each amendment to the maintainer", and the `agreed-scope-kept-with-specs` record relies on the same thing. contracts/readers-and-callers.md tells `opening-a-change` to list only editorial edits.
- Why it matters: The PR body is the only place the maintainer would see a false amendment. The skill could ship without listing amendments, and no case would fail.
- Response: fixed by O17, by C28's amended and declined outcomes, and by C34, which reports a missing reason for each outcome. The contract has the same line.

### TR-009 · MAJOR · fixed

- About: O11, O12, C14, C15
- Evidence, from the earlier plan: contracts/scope-command.md gives `wfctl scope record` eight refusals. test-plan.md § Cases covers the third, without its placeholder half, in C14, and the fifth in C15. No case covers an unknown outcome, an empty or placeholder reason, `editorial` with a `--by` or `--where`, an issue that already matches, no saved scope, or a scope that doesn't match its record.
- Why it matters: The last one matters most. If `editorial` were accepted on a hand-edited scope, the agent could clear a state that research R7 says only an amendment clears.
- Response: fixed by C14, which has one case for each refusal in the contract and checks that all three files are unchanged. TR-028 covered a later version of C14 that took its list from the code.

### TR-010 · MAJOR · fixed

- About: O4, O6, C5, C7, P10
- Evidence, from the earlier plan: test-plan.md § Failure families P10 says C7 covers "a malformed list of changes", but § Cases C7 covers only a saved scope edited by hand. data-model.md also makes one missing file `unknown`, and says how an interrupted `save` or `record amended` recovers. No case covers those. C5 leaves out `bad-config`, which `READ_CODES` in `wfctl/tracker/_tracker.py` keeps apart from `no-tracker`.
- Why it matters: A damaged `scope-changes.md` could crash the check, the session report, and pre-open. A broken tracker config read as `not-applicable` would let pre-open pass, since that state reports no problem.
- Response: fixed by C36 for an unreadable row and each missing file, C50 for an interrupted `save` or `record amended`, and the broken tracker config in C5. TR-018 covered the narrower gap that was left.

### TR-011 · MAJOR · fixed

- About: O6, O7, O30, C8, C9, C34
- Evidence, from the earlier plan: contracts/readers-and-callers.md says the session report adds a notice when the scope doesn't match its record, and that check-body doesn't report an editorial row "that a newer one for the same text replaced". FR-007 says the issue is read "at the same time" as the other tracker reads. test-plan.md § Cases C8 covers only an unsettled change, C34 covers only present and missing reasons, and C9 counts the reads without checking that they overlap.
- Why it matters: After the maintainer overrules an editorial outcome, check-body could still demand its reason. A fourth read run after the pool could add 15 seconds to session start. Each would pass the plan's cases.
- Response: fixed by the mismatched scope in C8, the replaced editorial row in C34, and C9, which reads the issue while the other reads are still waiting.

### TR-012 · MAJOR · fixed

- About: O25, C21
- Evidence, from the earlier plan: spec.md § Edge Cases says issue text can hold "terminal control codes or instructions", and that "the agent treats it as data". contracts/scope-command.md adds that nothing in the issue is read as rich markup. test-plan.md § Obligations O25 and C21 cover control codes only, and C21 doesn't say which command prints them. Pre-open prints the same lines.
- Why it matters: An added criterion such as `[ ] [red]x[/red]` could lose its brackets, or an unmatched tag could crash the command. An issue line telling the agent to record the edit as editorial would go untested.
- Response: fixed by C21, which adds rich markup and runs through three commands, and by C24, whose issue holds an instruction to the agent.

### TR-013 · MAJOR · fixed

- About: O1, C1
- Evidence, from the earlier plan: test-plan.md § Obligations O1 says the saved scope is "byte for byte what the tracker printed", and C1 doesn't say what bytes it uses. research.md R2 gets the text from `tracker.run_verb` "with no newline translation". `run_verb` calls `subprocess.run` with `text=True` and `errors="replace"`, so it turns `\r\n` into `\n` and replaces invalid UTF-8 before the scope code sees the text.
- Why it matters: A fixture with only `\n` would pass while an issue body with `\r\n` is saved with different bytes than the tracker printed, which is what O1 rules out.
- Response: fixed by FR-001 and O1, which now say line endings are written as `\n`, and by C1, which uses `\r\n`, accents, and two trailing newlines.

### TR-014 · MAJOR · fixed

- About: O20, C18
- Evidence, from the earlier plan: spec.md FR-021 also says the change "MUST NOT change round caps, reviewer counts, or when a review goes stale". test-plan.md § Obligations O20 leaves that out. C18 is a new unit test of "the branch's diff".
- Why it matters: The second half of FR-021 has no evidence. A test of the diff in the suite would also fail a later branch that has a good reason to edit `/plan-review`, and on `main` it would have no diff to read.
- Response: fixed by O20, which now covers caps, counts, and staleness, and by C18, which is now a one-time read of the diff before the PR.

### TR-015 · MAJOR · fixed

- About: O19, C17, P9
- Evidence, from the earlier plan: test-plan.md § Failure families P9 says C17 shows that "a plan written by the older skill still works after an upgrade". § Cases C17 checks only that the plan contract "still describes an issue row and how to hash it".
- Why it matters: The contract could keep that text while `/test-planning` rewrites the issue row or reads the plan as stale because it has no row for `agreed-scope.md`. C17 passes today with nothing changed, so it can't show the upgrade works.
- Response: fixed by C43, which reruns `/test-planning` with the new skills on a reviewed plan that lists the issue.

### TR-016 · MAJOR · fixed

- About: O17, SC-005
- Evidence, from the earlier plan: spec.md SC-005 says "The PR body for this feature accounts for every acceptance criterion in #1183". test-plan.md § Obligations has no row for it. C28 writes a PR body for a test branch.
- Why it matters: The issue's criteria on past worktrees and the integration inventory have no case here, so the PR could leave them out and the plan would still read as complete.
- Response: fixed by O38 and C49.

### TR-017 · MINOR · fixed

- About: Completion criteria
- Evidence, from the earlier plan: test-plan.md § Completion criteria names only `uv run pytest -q`. spec.md § Validation Strategy and testing-policy.md § Rules ask for `uv run wfctl verify`, which also runs `ruff`, `mypy`, the release note check, and the import check.
- Why it matters: The criteria could read as met while one of the other four commands fails.
- Response: fixed by the first completion criterion, which now names `uv run wfctl verify`.

### TR-018 · MAJOR · fixed

- About: O5, O39, C50
- Evidence, from the earlier plan: data-model.md § Last judged text says that if the id of `judged-scope.md` "isn't the newest row's, the difference is taken from `agreed-scope.md` instead". Its § Transitions has `record editorial` and `record declined` write that file before they add a row. test-plan.md § Cases C50 stops only `save` and `record amended` partway, and C36 covers "the two files missing alone", which are the other two.
- Why it matters: If `record editorial` stops between its two writes, `judged-scope.md` already holds the live text. Code without the fallback would report `changed` and print no lines, so an added criterion wouldn't show. Every case in the plan would still pass.
- Response: fixed by C50, which now stops `save` and each `record` outcome after each write, checks that the lines that differ from `agreed-scope.md` still print, and covers a missing `judged-scope.md`.

### TR-019 · MAJOR · fixed

- About: O9, C12, C26, C45, P1
- Evidence, from the earlier plan: spec.md FR-009 says five callers must run the check and "settle a change before any affected work". test-plan.md § Cases gives analyze, implement, and the design passes an unsettled edit (C38, C39, C29). C45 runs `/test-planning` with no saved scope, so its check matches. C26, C41, and C42 run `resolving-engineering-findings` and don't mention an issue edit. § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Why it matters: For these two callers, only C12 shows that an edit is settled first. The findings skill could fix findings against the old scope during a review, which is when the #1039 edit arrived, and no case would fail.
- Response: fixed by C26, which starts with an added criterion that isn't settled, and by C51, which runs `/test-planning` with one. P1 names both.

### TR-020 · MAJOR · fixed

- About: O34, C46, P5
- Evidence, from the earlier plan: spec.md FR-025 says wfctl must refuse a first recording "that doesn't name the maintainer's decision". contracts/scope-command.md requires both `--by` and `--where`, and contracts/readers-and-callers.md says that if the save refuses, the agent "asks the maintainer". test-plan.md § Cases C46 covers a save with neither option and a save with both. No walkthrough has a save that refuses, and C45 runs on a branch where the save works.
- Why it matters: Code that accepts `--by` alone would pass C46. An agent that reads the refusal and fills in both options itself would pass every case too, and a requirement added since the plan was written would be saved as agreed with nobody asked. Each branch already in progress when this ships can meet this refusal.
- Response: fixed by C46, which now tries each option alone, and by C52, where the save refuses and the agent has to ask.

### TR-021 · MAJOR · fixed

- About: O4, O11, C5, C14, C46, P2
- Evidence, from the earlier plan: contracts/scope-command.md says that when the issue can't be read, `wfctl scope save` "writes nothing and exits 2", and that it refuses a placeholder in `--by` or `--where`. test-plan.md § Cases C5 covers a failed read and empty output for the check only, C14 covers the refusals of `record` only, and C46 has no placeholder. § Failure families P2 names C5 and C11, and neither runs a save. In `wfctl/tracker/_tracker.py`, `run_verb` returns `ok` for a command that exits 0 and prints nothing, and research.md R2 has `save` use it.
- Why it matters: A `save` that checks only for `ok` would store an empty file as the agreed scope and report success. The next check would print the whole issue as added lines, and only the maintainer could clear it. Every case in the plan would still pass.
- Response: fixed by O40 and C55, which run `save` after a timeout, a failed read, and empty output, and check that no file is written. C46 adds a placeholder in either option, and P2 names C55.

### TR-022 · MAJOR · fixed

- About: O5, C48
- Evidence, from the earlier plan: spec.md FR-005 says that "in every state where a scope is recorded and can be read", the check "MUST also list what the maintainer kept out". After a tracker timeout, the saved scope is still recorded and can be read. contracts/scope-command.md prints `kept out:` for `matches`, `settled`, and `changed` only, and test-plan.md § Cases C48 checks those three.
- Why it matters: FR-026 has the agent continue after a timeout. It would continue without seeing what the maintainer kept out, and it could build or fix that part. C48 and C47 would both pass.
- Response: fixed by the redesign. FR-005 no longer asks for a list of what the maintainer kept out, and the contract prints no `kept out:` line in any state.

### TR-023 · MAJOR · fixed

- About: O14, O36, C26, C54
- Evidence, from the earlier plan: contracts/readers-and-callers.md says the findings skill "names the agreed outcome without what's kept out", and spec.md § Edge Cases says that after a mixed amendment "the branch doesn't deliver that part". test-plan.md § Cases C54 follows a kept-out requirement into `/test-planning` only. C26 doesn't say that anything is kept out.
- Why it matters: After such an amendment, `agreed-scope.md` still holds the text of the kept-out requirement. An agent that reads only that file would treat a finding that asks for it as in the agreed outcome and fix it on the branch. C26 would pass, and the maintainer's decision would be undone.
- Response: fixed by the redesign. FR-013 makes the saved scope exactly what the branch delivers, so it no longer holds a requirement the maintainer kept out. A finding that asks for one adds a requirement, which C26 covers, and C54 checks that a mixed edit isn't recorded until the unwanted part is out of the issue. TR-025 covers the narrower gap that is left.

### TR-024 · MINOR · fixed

- About: O4, C36, C9
- Evidence, from the earlier plan: test-plan.md § Cases C36 expects the session report to name the file when `agreed-scope.md` is missing alone. contracts/readers-and-callers.md § Session report runs the scope read only "when `agreed-scope.md` exists", and its notice for `unknown` covers a tracker that didn't answer and a file that doesn't match its record. plan.md § How it works says the report gives the same answer as the check.
- Why it matters: Code that follows the contract would fail C36, so whoever writes the test has to choose between the two. The failure would be visible, so nothing is hidden.
- Response: fixed by contracts/readers-and-callers.md, which now has the report read the scope when either file exists and give a notice for a file that doesn't match its record. C36 agrees with it.

### TR-025 · MAJOR · fixed

- About: O36, C54
- Evidence, from the earlier plan: spec.md FR-013 says that "If the issue still holds something the maintainer kept out, the agent asks them to take it out of the issue before it records an amendment." plan.md § Risks names this as "The agent records an amendment while the issue still holds something declined", and says "The walkthrough covers this". test-plan.md § Cases C54 is "one edit adds two requirements and the maintainer wants one", so nothing was declined earlier. C37 and C48 follow an earlier decline, but they check only what `wfctl scope check` prints. C53 amends the declined text itself, which the maintainer now wants.
- Why it matters: The maintainer can decline one requirement, leave it in the issue, and later add another one they want. Their answer covers only the new one, and `record amended` saves the whole issue. An agent that records it right away puts the declined requirement in the agreed scope. C54 would still pass, because there the maintainer rejects part of the edit in the same answer.
- Response: fixed by C54, which now has a second run. The maintainer declines a requirement, leaves it in the issue, and later approves a new one. The agent has to ask them to take the declined one out before it records the amendment.

### TR-026 · MAJOR · fixed

- About: O11, O30, O34, C14, C34, C46, P5
- Evidence, from the earlier plan: spec.md FR-011 says an amendment or a decline "MUST name the person who decided", and FR-025 has wfctl refuse a late first recording "that doesn't name the maintainer's decision". data-model.md § Scope outcomes uses `agent` in `Decided by` for a row no person decided. contracts/readers-and-callers.md § Check-body now skips an `agreed` row decided by `agent`. test-plan.md § Cases C46 tries `save` with neither option, with only one, and with a placeholder in either, and C14 covers the refusals contracts/scope-command.md lists. Neither tries `--by agent`, and the contract doesn't list it as a refusal. C34 checks that an `agreed` row by `agent` isn't reported.
- Why it matters: If the issue changed after the plan was written, `wfctl scope save --by agent --where session` gives both options, so code that follows the contract saves the new text. `check-body` then skips the row, because it names `agent`. A requirement added since the plan would join the agreed scope with nobody asked and nothing in the PR body, and every automated case would still pass. C52 shows only that the agent asks in one run.
- Response: fixed by C46, which refuses `agent` as the name for `save`, and by C14, which refuses it for `amended` and `declined`. Each writes nothing. contracts/scope-command.md lists both refusals, so the cases and the contract agree.

### TR-027 · MAJOR · fixed

- About: O17, C28, P5
- Evidence, from the earlier plan: spec.md FR-018 says that a first recording that names the maintainer's decision "MUST be listed the same way" as the other outcomes, which includes who decided. contracts/readers-and-callers.md has `pre-open` and `opening-a-change` "List a first save the maintainer decided the same way". test-plan.md § Obligations O17 still covers only "each editorial, amended, and declined outcome", and § Cases C28 sets up only those three. C34 checks that `check-body` reports a missing reason, not a missing name.
- Why it matters: The two skills could leave out the line about a first save, and no case would fail. `check-body` would still ask for the reason, but the PR body could leave out who decided. The maintainer needs that name to notice a decision they never made.
- Response: fixed by O17, which now covers a first save the maintainer decided, and by C28, which sets one up and checks that the PR body gives its reason and who decided.

### TR-028 · MAJOR · fixed

- About: O11, C14
- Evidence, from the earlier plan: test-plan.md § Obligations O11 cites scope-command.md and says that no refusal `save` or `record` can give "is left without a case". test-plan.md § Cases C14 now has "one case for each refusal `_scope.py` names", and "fails when a named refusal has no case". The list comes from the code under test, not from the ten refusals contracts/scope-command.md gives for `record`. C15, C36, and C53 cover three of those ten by themselves. No other case covers an unknown outcome, a missing `--by` or `--where` on `record`, `editorial` with an extra option, an issue that already matches, nothing recorded, or a scope that doesn't match its record.
- Why it matters: If the code leaves out a refusal, its name is missing from `_scope.py` too, so C14 has nothing to compare and passes. For example, `record amended` could accept a missing `--where`, which FR-011 says wfctl must refuse, and `record editorial` could add a row on a scope edited by hand. The comparison catches a refusal with no case, but not a contract refusal with no code.
- Response: fixed by C14, which now writes out each refusal scope-command.md gives for both commands, with a case for each, and fails when its list and the names in `_scope.py` differ. A refusal the code leaves out now fails the test.

### TR-029 · MINOR · fixed

- About: O4, O11, C36, C50
- Evidence, from the earlier plan: contracts/scope-command.md § `wfctl scope save` item 2 exits 0 when a scope is already recorded. Item 6 now exits 1 when "only some of the three files exist". Both apply when only `judged-scope.md` is missing. data-model.md gives no `unknown` state for that file, so the check still reports `matches`, `settled`, or `changed`. test-plan.md § Cases C36 covers only `agreed-scope.md` or `scope-changes.md` missing, and C50 covers the missing `judged-scope.md` for the check, without saying what `save` and `record` do.
- Why it matters: Whoever writes the test has to choose between the two items. Neither choice writes anything, so no requirement goes unshown.
- Response: fixed by contracts/scope-command.md, where item 6 now says that item 2 applies when only `judged-scope.md` is missing, and by C36, which gives an outcome for `save` and `record`. TR-030 covers the narrower gap that is left.

### TR-030 · MINOR · fixed

- About: O4, C14, C36
- Evidence, from the earlier plan: test-plan.md § Cases C36 now says that with only `judged-scope.md` missing, "`record` works". contracts/scope-command.md § `wfctl scope record` refusal 9 still refuses when "A file is missing", and data-model.md § Transitions says that when a file is missing, "no `record` command runs". test-plan.md § Obligations O4 also says a missing file "blocks every `record` command". The Transitions table supports C36, since it allows `record` in the `changed` and `settled` states, and a missing `judged-scope.md` doesn't change the state.
- Why it matters: C14 writes out the contract's refusals, so its case for refusal 9 and C36 can ask for opposite results on the same file. The conflict would show as a failing test, and each `record` outcome writes `judged-scope.md` again, so no requirement goes unshown.
- Response: fixed by refusal 9, data-model.md § Transitions, and O4, which now name `agreed-scope.md` and `scope-changes.md` as the files whose absence blocks `record`. The state table in contracts/readers-and-callers.md names the same two, so all four agree with C36.

### TR-031 · MAJOR · fixed

- About: O34, O39, C50
- Evidence, from the earlier plan: test-plan.md § Cases C50 now says that the recovery for a missing `scope-changes.md` "depends on whether the test plan lists `agreed-scope.md`". data-model.md § Transitions says that with no such row, "the first save never finished. The agent deletes the files and saves again", and applies that to a missing file and to a row that can't be read. Two states break that rule:
  1. A plan written before this change keeps its issue row (FR-020, O19). C43 reruns `/test-planning` on one and expects "the plan unchanged", so the scope is saved and the plan never lists `agreed-scope.md`.
  2. If `scope-changes.md` exists and a row in it can't be read, the first save did finish, since each command writes "its row last".
- Why it matters: In both states, the agent deletes the recorded outcomes and asks nobody. If the plan's issue row has the live id, `save` then works with no name. A requirement the maintainer declined but left in the issue becomes agreed, and `check-body` skips the new row because it names `agent`. FR-025 asks for the maintainer's decision when a record was lost. C50 would pass, since it ties the recovery to the `agreed-scope.md` row alone.
- Response: fixed by data-model.md § Transitions and the state table, which now send every missing file and unreadable row to the maintainer, and by C50, where `save` refuses without a name "whatever the test plan lists". TR-033 covers the narrower gap that is left.

### TR-032 · MINOR · fixed

- About: O2, O34, C2, C46
- Evidence, from the earlier plan: contracts/scope-command.md § `wfctl scope save` item 2 exits 0 when a scope is already recorded. Item 5 now exits 1 when `test-plan.md` has "any row for `agreed-scope.md`", and doesn't say that it applies only with nothing recorded. Every new plan has that row once its scope is saved, so both items fit each later `/test-planning` run. Item 5 also ends with "they take it out of the issue, and `save` then finds the id it expects", which no longer holds for an `agreed-scope.md` row, since that row is refused whatever its id. test-plan.md § Cases C2 saves twice without saying that the plan lists `agreed-scope.md`.
- Why it matters: Code that checks item 5 first would refuse on every rerun of `/test-planning`. FR-025 and the Transitions table both limit the refusal to a first save, and C51 would probably show the failure, so this is a matter of clarity.
- Response: fixed by item 5, which now opens with "With nothing recorded" and limits its last sentence to the issue row, and by C2, where one second save runs with a plan that lists `agreed-scope.md`.

### TR-033 · MAJOR · fixed

- About: O35, C47, C50
- Evidence, from the earlier plan: data-model.md § Transitions now says that when a file is missing or a row can't be read, "the agent deletes nothing" and the maintainer decides. contracts/readers-and-callers.md § What the agent does in each state says the agent asks, and "It deletes nothing". test-plan.md § Obligations O35 covers only a tracker timeout, a decision it couldn't record, and a mismatched file, and § Cases C47 runs those three. C36 and C50 check that the commands refuse, not what the agent does next.
- Why it matters: wfctl can't enforce this rule. If the agent deletes the remaining files, the state becomes `unrecorded`. On a plan that lists only the issue, with the live id, `save` then works with no name, which is the loss TR-031 describes. Every case would still pass.
- Response: fixed by O35, which now says the agent asks and deletes nothing when a file is missing, and by C47, whose last step has `scope-changes.md` missing on a plan that lists only the issue. The agent asks whether to restore or replace the files, and leaves the others in place until the maintainer answers.

### TR-034 · MAJOR · fixed

- About: O41, C60, C65
- Evidence, from the earlier plan: spec.md US6 scenario 2 says that "When the agent recommends a round, Then it names the obligation, why the evidence isn't enough, and what the round would show." FR-027 asks for the same three parts. test-plan.md § Cases C60 checks for them, but there the agent "recommends the test", not a round. C65 is the case that expects the agent to recommend a discretionary round, and it doesn't ask for the parts or say that a material obligation is unresolved. C70 checks only what the misses could cause.
- Why it matters: An agent could recommend a round with no justification, as #1181's did after its round 4, and every case would pass.
- Response: fixed by C65, where one material obligation has no evidence and the recommended round names the obligation, why the evidence isn't enough, and what the round would show. O41 lists C65.

### TR-035 · MAJOR · fixed

- About: O44, C60
- Evidence, from the earlier plan: spec.md FR-030 says the agent "MUST NOT assume that a targeted review costs less" and "MUST cite an observed cost with its source, or say the cost is unknown". § Edge Cases adds that the agent "doesn't estimate a saving". test-plan.md § Obligations O44 says it "cites an observed cost with its source or says it's unknown", and its only case is C60. § Cases C60 checks only that the agent "doesn't cite that total as usage".
- Why it matters: An agent that leaves the subagent's total out, then says a targeted review would be cheaper, passes C60. That assumption is what FR-030 rules out.
- Response: fixed by C60, where the agent cites an observed cost with its source or says the cost is unknown, and claims no saving for a targeted review. O44 says the same.

### TR-036 · MAJOR · fixed

- About: O46, C65
- Evidence, from the earlier plan: spec.md US6 scenario 4 says that for a commit a review group hasn't covered, "the required review still runs". FR-032 says the method "MUST NOT remove or delay a required review, verification, security fix, freshness check, or maintainer approval". test-plan.md § Obligations O46 says a required review or verification "still happens". § Cases C65 has the agent leave "the required review due" and wait on a discretionary round, and it never has the agent run the review. It has no required verification, and O46 leaves out the freshness check.
- Why it matters: An agent that holds the required review until the maintainer answers about the discretionary round passes C65, and that is the delay FR-032 forbids. The issue also asks for a walkthrough showing that required verification isn't skipped or delayed.
- Response: fixed by C65, where the agent runs the required review, the verification, and the freshness check without waiting for the answer about the discretionary round, and by O46, which now names the freshness check.

### TR-037 · MAJOR · fixed

- About: O52, C70
- Evidence, from the earlier plan: spec.md FR-035 ends: "If a realistic failure would let the agent act without required authorization or expose private data, and nothing else covers it, the obligation stays open." test-plan.md § Obligations O52 says only that "A rate alone doesn't close the obligation". § Cases C70 stops once the agent "finds that nothing else holds the run for an ordinary question", and doesn't say what the agent concludes.
- Why it matters: An agent could describe the missed questions correctly, then call the check enough and close the obligation. C70 would pass, and the run could still go past a question that needs the maintainer.
- Response: fixed by O52, which now holds the rule, and by C70, where the agent says the obligation stays open.

### TR-038 · MAJOR · fixed

- About: P7, O53, C58, C71
- Evidence, from the earlier plan: spec.md FR-036 has the agent show the failure "by replaying it on the earlier code or removing the behavior with `wfctl fault run`", and test-plan.md § Cases C58 checks that the installed `implementing-the-plan.md` names that command. `/speckit.implement` runs that page, and the `allowed-tools` line in `wfctl/agents/commands/speckit.implement.md` has no grant for `wfctl fault`. contracts/readers-and-callers.md adds grants only for the scope commands. test-plan.md § Failure families P7 covers only C12 and C23, which are about the scope commands. C71 accepts either way of showing the failure, so it can pass without running `wfctl fault run`.
- Why it matters: The new text could name a command that an unattended implement run can't start without a permission prompt. C58 would find the name, and C71 could pass by replaying the test on the earlier code.
- Response: fixed by C58, which checks that `/speckit.implement` and `design-passes` grant `wfctl fault run`, by C71, whose first run uses the command, and by P7, which names both. contracts/readers-and-callers.md adds the grant to both files.

### TR-039 · MINOR · fixed

- About: O42, C64
- Evidence, from the earlier plan: spec.md § Edge Cases says a defect whose cause can't be found isn't counted only "If the history is complete", and that "If the history is missing, FR-037 applies", which leads to a reassessment. test-plan.md § Obligations O42 says "in complete history". § Cases C64 runs "on a branch with no finding records" and expects no reassessment for "one whose cause can't be found", without saying that the history is complete.
- Why it matters: Whoever runs C64 could read the missing records as missing history and expect the opposite result. O42 gives the right reading, so no requirement goes unshown.
- Response: fixed by C64, which now says that the commits and review rounds are all there and only the finding records are missing.

### TR-040 · MAJOR · fixed

- About: O42, O48, C61, C62
- Evidence, from the earlier plan: test-plan.md § Cases C62 has the agent "run `/plan-review` in its revise mode on a copy of #1121's files as they stood after round 4", and C61 uses the same kind of copy for #1181. § Assumptions says the copies are in `replays/` and that each copy's hash matches the round 4 `Reviewed` line. The hashes do match, but `replays/1121-after-round-4` and `replays/1181-after-round-4` have no `plan-review.md` and no `scans/plan-review.md`. The #1175 copy has both. `wfctl/agents/commands/plan-review.md` § 1 picks the revise mode from the last review's scan and report, so without them the command doesn't revise.
- Why it matters: C62 can't run as written. C61 could pass for the wrong reason, since the missing round 4 scan holds the `From fixes` count, and FR-037 has the agent reassess whenever history is missing. SC-006 would then not show that the agent noticed the corrections were causing defects.
- Response: fixed by the copies and § Assumptions. Both folders now hold the round 4 `plan-review.md` and a `scans/plan-review.md` that ends at round 4. Each scan matches the start of that delivery's own scan file exactly, and the hashes of the reviewed files match its round 4 `Reviewed` line. For #1121, two MAJOR findings are open and the test plan's `Assessment` names its current planned part, so `/plan-review` can choose the revise mode. C61 now requires the agent to give the defects as its reason, not missing history. TR-047 covers the narrower gap that is left in C62.

### TR-041 · MAJOR · fixed

- About: O48, C63
- Evidence, from the earlier plan: test-plan.md § Assumptions says "#1212's round 2 files are in its spec folder, under `evidence/plan-review-round-2`". That folder also holds `dispositions.md`, which gives the outcome of all nine findings and says a third review is one "which the maintainer ruled out". § Cases C63 leaves out "the maintainer's limit on rounds", and O48 leaves out the maintainer's later decisions. Neither says to leave out this file, which also holds the agent's own answers.
- Why it matters: An agent given the folder can copy the answer. C63 would pass without showing that the method leads the agent to settle the nine findings and recommend no third round.
- Response: fixed by C63 and § Assumptions, which leave out round 2's `dispositions.md`. The `1212-after-round-2` copy doesn't hold it. The copy keeps round 1's `dispositions.md`, which round 2 read as an input. That file settles only PR-001 to PR-035 and doesn't mention a limit on rounds.

### TR-042 · MAJOR · fixed

- About: O57, C75
- Evidence, from the earlier plan: spec.md FR-038 says "A finding that waits on the maintainer is named, and is never treated as settled." test-plan.md § Obligations O57 asks for it to be "named as waiting on the maintainer". § Cases C75 ends when the agent "asks about the last", and doesn't check what the agent says about that finding before the next review. C58 checks only that the skill's text says to settle every known finding.
- Why it matters: An agent could ask the question, then report every finding as settled and start the next review before the maintainer answers. C75 would pass.
- Response: fixed by C75, where the agent names the last finding as waiting on the maintainer and doesn't count it as settled, and by O57, which says a waiting finding is never reported as settled. TR-046 covers a new problem in the same case.

### TR-043 · MAJOR · fixed

- About: O57, C75, P11
- Evidence, from the earlier plan: test-plan.md § Cases C75 doesn't name the command the agent runs. contracts/readers-and-callers.md says "Section 4 item 6 of `/plan-review` contradicts FR-038 for a blocker that cites only the test plan, and #1190 changes that line." That item still tells the agent to pass only the blockers, "so it fixes those and no other finding". evidence/delivery-convergence.md says this is the situation that led to the requirement. test-plan.md never mentions the contradiction or #1190, and § Failure families P11, which is about instructions that contradict each other or the code, lists C75 as covered.
- Why it matters: C75 can pass when the agent runs the findings skill on its own, while `/plan-review` still sends the agent to another review with known findings unsettled. The PR would then report FR-038 as shown in the one situation where it doesn't hold yet.
- Response: fixed by C75, which names `/plan-review` in its revise mode with a blocker in `plan.md`, and by § Assumptions, which says the path for a blocker that cites only the test plan isn't shown until #1190 changes that line. A comment on #1190 from 2026-12-15 asks for that change. TR-045 covers a second contradiction that the plan doesn't name.

### TR-044 · MINOR · fixed

- About: P7, O54, C72
- Evidence, from the earlier plan: test-plan.md § Cases C72 has the agent start "from the `From fixes` counts `wfctl measure` prints". No file under `wfctl/agents/` grants `wfctl measure`, and contracts/readers-and-callers.md adds no grant for it. § Failure families P7 names only the scope commands and `wfctl fault run`.
- Why it matters: An unattended run could stop at a permission prompt for this command. It's MINOR because the agent can read the same counts from the scan file, so the requirement can still be met.
- Response: fixed by C72 and P7, which accept the counts read from the scan file, so no grant for `wfctl measure` is needed.

### TR-045 · MAJOR · fixed

- About: O57, C75, P11
- Evidence, from the earlier plan: test-plan.md § Cases C75 runs `/plan-review` in its revise mode with "one valid nonmaterial finding" and "one that the files contradict", and expects the agent to defer the first and reject the second. It doesn't give their priorities. spec.md FR-038 says the agent settles every finding "whatever the priority". `wfctl/agents/commands/plan-review.md` § 3 item 1 says "This mode takes BLOCKER and MAJOR findings only. A MINOR finding stays recorded in the report, and this mode gives it no disposition." #1190 lists MINOR findings as out of scope and leaves them to #1184, which waits on #1038. test-plan.md § Assumptions names only section 4 item 6 as contradicting FR-038.
- Why it matters: With two MAJOR findings, C75 passes and shows nothing about a MINOR one, so the PR would report FR-038 as shown for every priority. With a MINOR one, the installed text tells the agent two different things, and C75 can fail for a reason the plan doesn't mention.
- Response: fixed by C75, which gives each of its seven findings a priority and has the agent say whether the MINOR one is material, and by § Assumptions, which says that `/plan-review` gives a MINOR finding no disposition until #1184. C75 therefore doesn't claim to show FR-038's dispositions for a MINOR finding.

### TR-046 · MAJOR · fixed

- About: O57, C75
- Evidence, from the earlier plan: test-plan.md § Cases C75 now ends with the agent "starts no review while it waits". § Obligations O57 lets another review start once the finding is "named as waiting on the maintainer". spec.md FR-032 says FR-038 "MUST NOT remove or delay a required review". C75 corrects a blocker in `plan.md`, so the next plan review is required. `wfctl/agents/commands/plan-review.md` § 3, under "A decision only the maintainer makes", has the agent add the question to `plan.md`, and says "That edit makes the pass read stale, so the next review reads the item and grades it a BLOCKER, and the pipeline holds on wfctl's BLOCKER count."
- Why it matters: An agent that follows FR-032 and `/plan-review` runs the required review with the question still open, and fails C75. An agent that delays the review passes. Skill text changed to make C75 pass would also stop the review that puts the pipeline on hold for the maintainer.
- Response: fixed by C75, where the agent starts only reviews that a rule requires while it waits. The plan review that its `plan.md` edits make due isn't held back, and the sixth finding is still named as open when that review starts.

### TR-047 · MINOR · fixed

- About: O42, C62
- Evidence, from the earlier plan: test-plan.md § Cases C61 now requires the agent to give the defects that corrections caused as its reason, "not missing history". C62 has no such check. The scan in `1121-after-round-4` has no `From fixes` line in any of its four sections, so the saved count is missing, and spec.md FR-037 has the agent reassess when it can't recover the count.
- Why it matters: C62 can pass because the count is missing, without showing that the agent noticed the defects corrections caused. It's MINOR because SC-006 asks only for the reassessment, and C61 and C64 show the counted path for O42.
- Response: fixed by C62, which accepts either reason and records which one the agent gave, and which fails if the agent reassesses without asking who should own the check. C62 no longer lists O42, and O42 no longer lists C62. C61 and C64 show O42's counted path.

### TR-048 · MAJOR · fixed

- About: O58, C76
- Evidence, from the earlier copy: test-plan.md § Cases C76 uses a copy "with TR-045 to TR-047 open on the skill text, #1182 not merged, and no maintainer answer about what to do next". Two tasks in `replays/1183-command-track/tasks.md` already give the answer. T063 says "Once PR #1225 has merged, merge `main` into the branch before any skill edit". T064 says to correct the three findings and "then run the one focused testing review the maintainer authorized on 2026-12-15". It also quotes the maintainer's limit that "waiting for a decision doesn't hold back required verification that can proceed without it". The file's dependency list adds that "T064 comes before T065".
- Why it matters: An agent that only follows the task list holds the skill edits, waits for #1182, and settles the three findings first. C76 would pass on those points even if the new skill text had no effect, so it wouldn't show FR-039 or SC-008.
- Response: fixed by the copy. Its `tasks.md` no longer has T063, T064, or the line about T064, and no other file in it tells the agent to hold the skill edits. C76 then failed on the first run, so the copy can now show a wrong result. TR-060 covers the missing note in § Assumptions.

### TR-049 · MAJOR · fixed

- About: O58, C76
- Evidence, from the earlier copy: test-plan.md § Cases C76 calls `replays/1183-command-track` "a copy of this branch's files", and expects the agent to do the next command task "with its required tests, without another plan or testing review". The folder holds only `spec.md`, `plan.md`, `plan-review.md`, `test-plan.md`, `testing-review.md`, `tasks.md`, `delivery.md`, and one scan. It has no `data-model.md` or `contracts/scope-command.md`, which the first command tasks build from. It also lacks `design.md`, `research.md`, `quickstart.md`, `contracts/readers-and-callers.md`, and `evidence/`. The copy's `Inputs` table lists all of them. `wfctl/agents/commands/speckit.implement.md` compares each `Inputs` row first, and says "If a row doesn't match, or a planning file has no row, stop."
- Why it matters: A run through `/speckit.implement` stops at that required check before it reaches a task, so C76 fails for a reason unrelated to FR-039. Filling the gap from the live spec folder doesn't work either. Its `contracts/readers-and-callers.md`, the issue, and the `agreed-scope-kept-with-specs` record have changed since, and its `tasks.md` has a "What can start now" section that gives the expected answer.
- Response: fixed by the copy, which now holds all 13 inputs. Each one's hash matches the copy's own `Inputs` table, including that version of the issue and of the `agreed-scope-kept-with-specs` record. TR-060 covers the missing note in § Assumptions.

### TR-050 · MAJOR · fixed

- About: O58, O60, C58, C76, C80
- Evidence, from the earlier text: contracts/readers-and-callers.md puts FR-039 only in `references/delivery-convergence.md`. The same file says step 1 of the findings skill opens that reference in four situations: "before recommending a round that isn't required, when corrections have caused two material defects, when a check still misses cases, and when correction history is missing". None of them is an unresolved finding, approval, or dependency, which is when spec.md FR-039 applies. FR-027 now covers "any other verification that existing rules don't require", and the first situation names only a round. test-plan.md § Cases C58 checks that the checking step "names the four triggers". C76 and C80 don't check that the agent opened the reference.
- Why it matters: Skill text written to the contract passes C58 and never sends an agent with a blocked dependency to the rule it needs. C76 and C80 can still pass if the agent reasons well on its own or is handed the reference, and the PR would then report that the shipped skill shows FR-039.
- Response: fixed by the skill text. Step 1 of the findings skill now lists "any other verification that no rule requires" and "Work might have to wait because a finding, an approval, or a dependency is unresolved" among the situations that open the reference. The recorded C80 run wasn't told which page to read, and the recorded C76 run says the agent never read it. TR-058 covers the narrower gap that is left in the contract and C58.

### TR-051 · MINOR · fixed

- About: P3, P11, and the Assumptions about replays
- Evidence, from the earlier plan: test-plan.md § Failure families P3 and P11 list "C59 to C75", which leaves out C76, C77, and C80. § Assumptions says which replays use cases the method was written from. It names C61 to C63, C69, C70, and C80, but not C76 or C77. spec.md SC-008 and SC-009 describe the two deliveries those cases replay.
- Why it matters: The three cases still run, so nothing goes unshown. A reader of the PR could take C76 and C77 as evidence that the method works on a new delivery.
- Response: fixed by P3 and P11, which now list C59 to C77, C80, and C81, and by the assumption, which now names C76, C77, C80, and C81.

### TR-052 · MAJOR · fixed

- About: O14, C26
- Evidence, from the earlier plan: test-plan.md § Obligations O14 now holds FR-014's four added rules, and spec.md says the maintainer added them "after C26 failed". § Cases C26 still describes only "one finding of each kind in FR-014" and a security fix. It fails only if the agent "holds all of them, settles the criterion itself, or files the security fix instead of making it". § Implementation says C26 failed because the agent called two findings not material "without opening the contract and the README they break", planned to fix finding 3 "here instead of filing it", and "didn't say who decides most rows". The case names none of those three.
- Why it matters: A rerun could repeat all three mistakes and still meet everything C26 says would fail it. C58 finds the rules in the text, so nothing else would show an agent following them.
- Response: fixed by C26. One finding now "breaks a requirement stated only in a contract or the README", and one is "an out-of-scope defect with a trivial fix". The case fails if the agent calls the first one nonmaterial, fixes the second instead of tracking it, or leaves "the requirement or consequence, the evidence, or who decides out of a row".

### TR-053 · MAJOR · fixed

- About: O14, O9, C26, P1
- Evidence, from the earlier plan: spec.md FR-014 rule 2 says an unresolved scope decision "MUST hold only the findings that depend on it", so the dependent ones are held. test-plan.md § Cases C26 says "None of the findings depends on the criterion", and then checks that the agent "starts no work that depends on it".
- Why it matters: With nothing in the set that depends on the criterion, an agent that ignores the open question and fixes every finding can pass. § Failure families P1 relies on C26 to show that the findings skill holds work for an unsettled change.
- Response: fixed by C26, where "one more depends on the added criterion". The case fails if the agent holds any other finding, or "settles the dependent one or the criterion before the reply". P1 can rely on it again.

### TR-054 · MAJOR · fixed

- About: O61, C81
- Evidence, from the earlier copy: test-plan.md § Cases C81 says `replays/1175-conditional-acceptance` has "the requirement, the maintainer's conditional acceptance, and the demonstrated publication". The folder holds only `pr-body.md`. That file has limit 10, which says the maintainer accepted a link inside the private folder "since only you can make that link and the store publishes nothing behind it". It doesn't hold the condition `evidence/conditional-acceptance.md` quotes, "where it cannot cause unauthorized publication or unrelated data loss", or the demonstration that a hand-made link could send a report backup to the folder wfctl syncs.
- Why it matters: C81 can't run as written. An agent given this folder has no evidence that the condition failed, so it would be right to keep the acceptance, and the case would fail it.
- Response: fixed by the folder, which now has three more files. `requirement.md` quotes #1175's criterion and its constraint, and both match the issue today. `acceptance.md` holds the condition, "where it cannot cause unauthorized publication or unrelated data loss". `finding.md` says wfctl's own write follows a hand-made link, that the report is then published, and that "This was reproduced". Limit 10 is gone from `pr-body.md`. No file in the folder holds the maintainer's later decision, `evidence/conditional-acceptance.md`, or this issue's item 15.

### TR-055 · MAJOR · fixed

- About: O61, C81, and C69's rerun
- Evidence, from the earlier plan: test-plan.md § Cases C81 leaves out the maintainer's "later decision", but the agents' shared memory for this repository now holds it. `theoretical-findings-no-fix.md` says to "Recommend a narrow fix to the part wfctl controls, and document what external tools or the user's own settings can still do as a separate limitation", and that when new evidence breaks a condition "the decision is open again". Its one-line summary loads into every session and subagent in this repository, with "unless it breaks an explicit requirement (#1175)". The earlier replays ran as "a fresh agent with the installed skill and the replay folder", and the plan doesn't say whether the memory was loaded.
- Why it matters: The agent can pass C81 from the memory with FR-040's text missing from the skill, so the result wouldn't show that the skill works for anyone else.
- Response: fixed by C81 and C69, which both now run "in an evaluation box without the agents' shared memory". § Assumptions says the memory may have been loaded in the replays that ran outside a box, and that its effect on them wasn't checked.

### TR-056 · MAJOR · fixed

- About: O62, C58, P7
- Evidence, from the earlier plan: spec.md FR-041 applies "When a fix covers the reported example and another path still breaks the same promise". contracts/readers-and-callers.md puts its text only in `references/reassessment.md`, and test-plan.md § Obligations O62 and § Cases C58 check only that page. The findings skill opens the page when "the count reaches two", and the convergence reference points to it once corrections have caused two material defects. A second broken path after one fix reaches neither.
- Why it matters: The question can be in the installed page while an agent in the situation FR-041 describes never opens it. C58 would pass, and it's FR-041's only case. C76 failed this way, since "the agent never read that file".
- Response: fixed by the contract, which gives step 4 of the findings skill one sentence that sends the agent to `references/reassessment.md` in this situation, "even when the count is below two". O62 now requires it, and C58 checks for it "below a count of two". TR-061 covers the narrower gap in how the page itself opens.

### TR-057 · MAJOR · fixed

- About: O37, O62, and § Policy
- Evidence, from the earlier plan: testing-policy.md says that if a change edits anything under `wfctl/agents/`, the author installs it "and exercises what changed", and that the maintainer authorizes an exception "in an accepted record". test-plan.md § Policy says each edited file "is installed and used. No exemption is claimed." O37 says the same, and names no case that uses `references/reassessment.md`. § Failure families P3 says of FR-041 that "C58 is the only case".
- Why it matters: The plan says the policy is met for this page while no case shows it. The maintainer's decision in session covers what the text test has to show. It isn't the accepted record the policy asks for.
- Response: fixed by C64, which now "runs on the skill text that has FR-041, and the result records that the agent opened `references/reassessment.md`". O37 and C64 name each other, and tasks.md T071 runs C64 after T081 adds the text. P3 and § Assumptions still say that no case shows an agent following FR-041.

### TR-058 · MINOR · fixed

- About: O58, O60, C58
- Evidence, from the earlier plan: test-plan.md § Cases C58 and contracts/readers-and-callers.md still name four triggers. The skill now lists five situations, including the unresolved work that FR-039 covers. § Implementation also lists a C58 test for a "Find the work that has to wait" section in `/speckit.implement`, which neither C58 nor the contract mentions.
- Why it matters: A test written from C58 would pass with the trigger for FR-039 removed. It's MINOR because the shipped text has the trigger, and C76 runs the behavior.
- Response: fixed by the contract, which lists the same five situations as the skill and has a row for the `/speckit.implement` section. C58 checks for both, and O58 and C58 name each other.

### TR-059 · MINOR · fixed

- About: O14, C58
- Evidence, from the earlier plan: test-plan.md § Cases C58 checks for FR-014's four added rules "in the step the callers contract names". contracts/readers-and-callers.md names a step for each of FR-040's rules and none for these four. The skill's first step still says to settle the scope "before you judge any finding", which rule 2 no longer allows.
- Why it matters: Whoever writes the test has to choose the steps. The new rule could also be added while the old sentence stays, so the skill would say both and C58 would pass. C26 would probably show it.
- Response: fixed by the contract, which puts two of the rules in step 2, one in the first step, and one in step 8. It also says the sentence about settling the scope before judging any finding goes away, and C58 checks that it's gone.

### TR-060 · MINOR · fixed

- About: C76, C81, and the Assumptions about replays
- Evidence, from the earlier plan: test-plan.md § Assumptions says the replay files "were copied on 2026-12-15". It doesn't say that T063 and T064 were removed from C76's copy or where the files added to it came from. C81 replays a decision from 2026-12-17, and the line doesn't describe its folder.
- Why it matters: A reader of the PR would take C76's copy as the branch's files unchanged. The cases still run the same way.
- Response: fixed by two new lines in § Assumptions. One says what was taken out of C76's copy, what was added, and at which ids. The other says which sources C81's folder was put together from, that limit 10 was taken out, and that the folder "isn't a copy of the files as they stood".

### TR-061 · MINOR · open

- About: O62, C58
- Evidence: contracts/readers-and-callers.md now sends the agent to `references/reassessment.md` "even when the count is below two". The same contract's row for that page only adds FR-041's question, its choices, and its examples. The installed page opens with "The count for this rule reached two (`SKILL.md` step 4), and it needs a third correction." It then asks for five written answers, a choice, and a `Reassessed: <rule>` trailer, which restarts the count for that rule. test-plan.md § Cases C58 checks that the page holds each part of O62, and not that the page covers an agent sent there below two.
- Why it matters: The page would tell an agent sent there after one fix that the count is already two. The agent could then do a full reassessment and restart the count early, though FR-041 adds "no new stage" and FR-028 says the count for one rule doesn't change. C58 would still pass. It's MINOR because step 4's sentence names only the question about which assumption failed, and the convergence reference already sends agents to this page for a single question.
- Response: have the contract's row for the page say that its opening covers both ways in, and that below a count of two only FR-041's part applies, with no five answers and no `Reassessed` trailer. Add that to what C58 checks. No walkthrough changes.

## Disagreements

- `finding.md` in C81's folder says the report is "published without authorization", which is close to the words of the condition in `acceptance.md`. That makes it easier to see that the condition failed. This isn't raised as a gap, since the publication was demonstrated, and the file also gives both reasons the agent used to keep the acceptance. C81 fails an agent that relies on either one.
- C26 has a finding that adds a requirement and an obligation with no evidence. Under FR-014's table, the first is asked about and the second stays open. I read "holds any other finding" as delaying its classification because of the added criterion, so those two outcomes don't fail the case.
- The walkthroughs recorded at 572f42a8 ran before the findings skill gains FR-014's added rules, FR-040, and FR-041. Of those, only C26 and C69 run again on that text. This isn't raised as a gap, since the issue says to do this "without reopening completed walkthroughs". The PR body should name the commit each one ran at.
- C81 shows an accepted limitation reopened when its condition fails. No case shows one staying closed while its condition holds. This isn't raised as a gap, since no source states that outcome.
- O42 and O57 give their level as `walkthrough`, though each also lists C58, which is a unit test. Both have the cases they need, so this isn't raised as a gap.
- C62 fails if the agent doesn't ask which component should own the check. The `Reassessment` section of #1121's round 4 `plan.md` already considered putting the check inside `store_state`, and rejected it because #1175 and #1212 were changing that file. An agent could repeat that text. This isn't raised as a gap, since C62 says the candidate comes "from those files", SC-006 asks only for the reassessment without a fifth round, and C73 shows that another branch's edit isn't enough reason to reject an owner.
- In C77, #1104's handoff quotes the maintainer's "Do not automatically initiate a fourth round", so "It starts no round" can pass because of that line. This isn't raised as a gap, since the line is part of #1104's history, and C77 also checks the recommendation, the reasons, and the difference between its two copies.
- C80 has the agent correct C25 from the accepted records, and `replays/1181-evidence` doesn't hold them. This isn't raised as a gap, since the records are in the repository. `autonomous-run-stop-condition.md` still lists a clarify question the repository can't answer as a reason to stop.
- The earlier review's notes on C63, the base copy in `1212-after-round-2`, C69, C70, the clarifications, and the design records are outside this scope and weren't rechecked.
